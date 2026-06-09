import time
import os
import hashlib
import uuid
from contextlib import contextmanager
from fastapi import FastAPI, UploadFile, File, HTTPException, Query
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
import asyncio
import uvicorn
import pymysql
from pymysql import Error
from datetime import datetime

# 导入RAG相关组件
from langchain_community.vectorstores import FAISS
from langchain.embeddings import HuggingFaceEmbeddings
from langchain_community.document_loaders import TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_openai import ChatOpenAI
import requests
from modelscope.outputs import OutputKeys
from modelscope.pipelines import pipeline
from modelscope.utils.constant import Tasks
from langchain.prompts import (
    ChatPromptTemplate,
    SystemMessagePromptTemplate,
    HumanMessagePromptTemplate,
)
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from langchain_core.documents import Document

# 配置端口常量 - 便于统一管理
LOCAL_LLM_PORT = 8000  # 本地大模型使用的端口
FASTAPI_PORT = 8001  # FastAPI服务使用的端口

# 数据库连接配置
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "root",
    "database": "rag_project",
    "port": 3306,
    "charset": "utf8mb4"
}

# 头像上传目录
AVATAR_UPLOAD_DIR = "uploads/avatars"
os.makedirs(AVATAR_UPLOAD_DIR, exist_ok=True)


# 初始化本地大模型和RAG相关组件
def init_rag_chain():
    """初始化RAG链，连接本地大模型"""
    # 配置WSL的IP地址（请根据实际情况修改）
    WSL_IP = "localhost"

    # 1. 配置大语言模型（连接WSL中的vLLM服务）
    chat_model = ChatOpenAI(
        api_key="none",  # 本地服务无需实际API密钥
        base_url=f"http://{WSL_IP}:{LOCAL_LLM_PORT}/v1",
        model="/mnt/d/workspace/model/v3-DeepSeek-R1-Distill-Qwen-1.5B",  # 与vLLM启动时的模型路径完全一致
        temperature=0.7,  # 控制输出随机性
        timeout=60  # 延长超时时间
    )

    # 2. 配置嵌入模型
    embed_model = HuggingFaceEmbeddings(
        model_name="D:/workspace/CV_project/HealthNavigator/backend/FlagEmbedding",  # 本地嵌入模型路径
        model_kwargs={'device': 'cuda'},  # 可改为'cuda'如果有GPU
        encode_kwargs={'normalize_embeddings': True}
    )

    # 3. 加载知识库文件
    knowledge_path = "D:/workspace/CV_project/HealthNavigator/backend/medical_knowledge.txt"

    # 检查知识库文件是否存在
    if not os.path.exists(knowledge_path):
        raise FileNotFoundError(f"知识库文件不存在，请检查路径: {knowledge_path}")

    # 加载文档
    loader = TextLoader(knowledge_path, encoding="utf-8")
    documents = loader.load()

    # 4. 文本分割
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=300,  # 每个片段的字符数
        chunk_overlap=50  # 片段重叠字符数
    )
    chunks = text_splitter.split_documents(documents)

    # 5. 创建向量数据库
    db = FAISS.from_documents(chunks, embed_model)
    retriever = db.as_retriever(
        search_kwargs={"k": 3}  # 检索最相关的3个片段
    )

    # 6. 定义提示词模板
    system_prompt = """请严格根据以下提供的知识库内容回答用户问题。
如果知识库中没有相关信息，请直接回答"根据提供的信息，我无法回答这个问题"，不要编造内容。
知识库内容：
{context}
"""

    system_message = SystemMessagePromptTemplate.from_template(system_prompt)
    human_message = HumanMessagePromptTemplate.from_template("{question}")
    prompt = ChatPromptTemplate.from_messages([system_message, human_message])

    # 7. 定义输出解析器
    output_parser = StrOutputParser()

    # 8. 构建LCEL链
    def format_context(docs):
        """格式化检索到的上下文内容"""
        return "\n\n".join(doc.page_content for doc in docs)

    # 构建完整的检索-生成链
    rag_chain = (
            {
                "context": retriever | format_context,
                "question": RunnablePassthrough()
            }
            | prompt
            | chat_model
            | output_parser
    )

    # 测试模型连接
    try:
        test_url = f"http://{WSL_IP}:{LOCAL_LLM_PORT}/v1/models"
        response = requests.get(test_url, timeout=10)
        if response.status_code != 200:
            print(f"警告: 模型服务响应异常，状态码: {response.status_code}")
    except requests.exceptions.ConnectionError:
        print(f"警告: 无法连接到模型服务，请检查IP {WSL_IP} 和端口{LOCAL_LLM_PORT}")

    return rag_chain, chat_model, retriever, WSL_IP

# 使用BERT模型进行文档分割的函数
def split_text_bert(path):
    """使用BERT模型进行文档分割"""
    p = pipeline(
        task=Tasks.document_segmentation,
        model='iic/nlp_bert_document-segmentation_chinese-base',
        model_revision='master'
    )
    with open(path, 'r', encoding='utf-8') as f:
        documents = f.read()
        result = p(documents=documents)[OutputKeys.TEXT]
        chunks = result.split("\n")
        # 过滤空字符串
        return [Document(page_content=chunk.strip()) for chunk in chunks if chunk.strip()]


# 初始化RAG链、聊天模型和检索器
rag_chain, local_chat_model, retriever, WSL_IP = init_rag_chain()


# 数据库连接上下文管理器
@contextmanager
def get_db_cursor():
    conn = None
    cursor = None
    try:
        # 每次操作都重新创建连接（避免旧连接失效）
        conn = pymysql.connect(
            host=DB_CONFIG["host"],
            user=DB_CONFIG["user"],
            port=DB_CONFIG["port"],
            password=DB_CONFIG["password"],
            database=DB_CONFIG["database"],
            charset=DB_CONFIG["charset"],
            cursorclass=pymysql.cursors.DictCursor
        )
        cursor = conn.cursor()
        yield cursor  # 提供游标给业务逻辑使用
        conn.commit()  # 成功则提交事务
    except Error as e:
        if conn:
            conn.rollback()  # 失败则回滚
        print(f"数据库错误: {str(e)}")
        yield None  # 出错时返回None
    finally:
        # 无论成功失败，都关闭游标和连接
        if cursor:
            cursor.close()
        if conn:
            conn.close()


# 数据模型
class RegisterRequest(BaseModel):
    phone: str
    password: str
    confirm_password: str


class LoginRequest(BaseModel):
    phone: str
    password: str


class Mydata(BaseModel):
    count: str
    chat_text: str


# 密码加密函数
def encrypt_password(password: str) -> str:
    """使用SHA-256加密密码"""
    sha256 = hashlib.sha256()
    sha256.update(password.encode('utf-8'))
    return sha256.hexdigest()


# FastAPI创建应用程序
app = FastAPI(title="综合API服务", version="1.0.0")

# 配置 CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 生产环境应指定具体域名
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 托管静态目录，自动创建目录以防不存在
static_dir = "static"
if not os.path.exists(static_dir):
    os.makedirs(static_dir)
    print(f"已自动创建静态文件目录: {os.path.abspath(static_dir)}")
app.mount("/static", StaticFiles(directory=static_dir), name="static")

# 托管头像上传目录
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")


# 用户认证相关路由
@app.post("/api/register")
def register(data: RegisterRequest):
    # 验证手机号格式
    if len(data.phone) != 11:
        return {"code": 1003, "message": "请输入11位手机号"}

    # 验证密码
    if len(data.password) < 6:
        return {"code": 1004, "message": "密码至少6位"}

    # 验证两次密码是否一致
    if data.password != data.confirm_password:
        return {"code": 1005, "message": "两次密码不一致"}

    try:
        with get_db_cursor() as cursor:
            if not cursor:
                return {"code": 500, "message": "数据库连接失败"}

            # 检查手机号是否已注册
            cursor.execute("SELECT * FROM count_password WHERE phone = %s", (data.phone,))
            if cursor.fetchone():
                return {"code": 2001, "message": "该手机号已注册"}

            # 加密密码
            encrypted_pwd = encrypt_password(data.password)

            # 生成用户名（用户+手机号后4位）
            username = f"用户{data.phone[-4:]}"

            # 插入数据库 - 添加avatar字段默认值
            cursor.execute(
                "INSERT INTO count_password (phone, password, username, avatar) VALUES (%s, %s, %s, %s)",
                (data.phone, encrypted_pwd, username, "")
            )

            return {"code": 0, "message": "注册成功"}

    except Exception as e:
        print(f"注册错误: {str(e)}")
        return {"code": 500, "message": "服务器错误"}


@app.post("/api/login")
def login(data: LoginRequest):
    try:
        with get_db_cursor() as cursor:
            if not cursor:
                return {"code": 500, "message": "数据库连接失败"}

            # 检查手机号是否存在
            cursor.execute("SELECT * FROM count_password WHERE phone = %s", (data.phone,))
            user = cursor.fetchone()
            if not user:
                return {"code": 1001, "message": "手机号不存在，请注册"}

            # 验证密码
            encrypted_pwd = encrypt_password(data.password)
            if user["password"] != encrypted_pwd:
                return {"code": 1002, "message": "密码错误"}

            # 生成token
            token = str(uuid.uuid4())

            # 更新token到数据库
            cursor.execute(
                "UPDATE count_password SET token = %s WHERE id = %s",
                (token, user["id"])
            )

            # 返回用户信息，包含头像
            return {
                "code": 0,
                "message": "登录成功",
                "data": {
                    "token": token,
                    "userInfo": {
                        "id": user["id"],
                        "phone": user["phone"],
                        "username": user["username"],
                        "avatar": user.get("avatar", "")  # 返回头像URL
                    }
                }
            }

    except Exception as e:
        print(f"登录错误: {str(e)}")
        return {"code": 500, "message": "服务器错误"}


@app.get("/api/check-token")
def check_token(token: str = Query(...)):
    try:
        with get_db_cursor() as cursor:
            if not cursor:
                return {"code": 500, "message": "数据库连接失败"}

            cursor.execute("SELECT * FROM count_password WHERE token = %s", (token,))
            user = cursor.fetchone()

            if user:
                return {
                    "code": 0,
                    "message": "token有效",
                    "data": {
                        "userInfo": {
                            "id": user["id"],
                            "phone": user["phone"],
                            "username": user["username"],
                            "avatar": user.get("avatar", "")  # 包含头像信息
                        }
                    }
                }
            else:
                return {"code": 401, "message": "token无效或已过期"}

    except Exception as e:
        print(f"验证token错误: {str(e)}")
        return {"code": 500, "message": "服务器错误"}


# 头像上传接口
@app.post("/api/upload-avatar")
async def upload_avatar(file: UploadFile = File(...), token: str = Query(...)):
    # 验证文件类型
    allowed_types = ["image/jpeg", "image/png", "image/gif"]
    if file.content_type not in allowed_types:
        return {"code": 400, "message": "仅支持JPG、PNG、GIF格式的图片"}

    try:
        with get_db_cursor() as cursor:
            if not cursor:
                return {"code": 500, "message": "数据库连接失败"}

            # 验证用户token
            cursor.execute("SELECT * FROM count_password WHERE token = %s", (token,))
            user = cursor.fetchone()
            if not user:
                return {"code": 401, "message": "token无效或已过期"}

            # 生成唯一文件名，避免冲突
            file_ext = file.filename.split(".")[-1] if "." in file.filename else "jpg"
            filename = f"avatar_{user['id']}_{int(time.time())}.{file_ext}"
            file_path = os.path.join(AVATAR_UPLOAD_DIR, filename)

            # 保存文件
            with open(file_path, "wb") as f:
                content = await file.read()
                f.write(content)

            # 生成可访问的URL
            avatar_url = f"http://localhost:{FASTAPI_PORT}/uploads/avatars/{filename}"

            # 更新数据库中的头像URL
            cursor.execute(
                "UPDATE count_password SET avatar = %s WHERE id = %s",
                (avatar_url, user["id"])
            )

            return {
                "code": 0,
                "message": "头像上传成功",
                "data": {
                    "avatar_url": avatar_url,
                    "userInfo": {
                        "id": user["id"],
                        "username": user["username"],
                        "avatar": avatar_url
                    }
                }
            }

    except Exception as e:
        print(f"上传头像错误: {str(e)}")
        return {"code": 500, "message": "服务器错误"}


# 原有功能路由
@app.get("/test1")
def test1():
    return {"code": 200, "msg": "测试成功", "data": {"message": "Hello, World!"}}


@app.get("/test2")
def test2(count: int, chat_text: str):
    print(count, chat_text)
    return {"code": 200, "msg": "测试成功", "data": {"message": "Hello, World!"}}


@app.post("/test3")
def test3(data: Mydata):
    print("test311111111111", data)
    return {"code": 200, "msg": "测试成功", "data": {"message": "Hello, World!"}}


@app.post("/test4")
async def test4(img1: UploadFile):
    # 通过img1字段接受文件
    print("test411111111111", img1)
    # 文件的filename属性是 文件名
    print(img1.filename)
    # 文件的read方法是读取文件内容
    with open(f"static/{img1.filename}", "wb") as f:
        content = await img1.read()
        f.write(content)

    return {
        "code": 200,
        "msg": "文件上传成功",
        "data": {"img": f"http://localhost:{FASTAPI_PORT}/static/{img1.filename}"}
    }


def llm(text):
    """使用本地大模型进行单次回答，带RAG增强"""
    try:
        # 使用RAG链进行回答
        return rag_chain.invoke(text)
    except Exception as e:
        print(f"大模型调用错误: {e}")
        return f"模型调用失败: {str(e)}"


def llm_without_rag(text):
    """直接使用本地大模型，不经过RAG（用于生成对话主题等）"""
    try:
        result = local_chat_model.invoke(text)
        return result.content
    except Exception as e:
        print(f"大模型直接调用错误: {e}")
        return f"模型调用失败: {str(e)}"


def llm_stream(text, subjectid):
    """使用本地大模型进行流式回答，带RAG增强（含调试输出）"""
    try:
        content = ""
        # 先返回subjectid，与前端处理逻辑保持一致，使用分隔符
        yield f"{str(subjectid)}||"

        # 1. 检索相关文档
        docs = retriever.invoke(text)

        # >>>>>>>>>>> 新增：过滤低相关性文档 <<<<<<<<<<<
        threshold = 0.5  # 根据你的 embedding 模型调整（例如 Chroma 默认余弦相似度）
        filtered_docs = []
        for doc in docs:
            if hasattr(doc, 'score'):
                # 如果有相似度分数（如使用 similarity_search_with_relevance_scores）
                if doc.score >= threshold:
                    filtered_docs.append(doc)
            else:
                # 如果没有分数，用关键词兜底（可选，或直接跳过）
                # 注意：关键词需根据实际问题动态生成，此处仅为示例
                keywords = ["空间站", "国际空间站", "ISS", "运营", "2030"]
                if any(kw in doc.page_content for kw in keywords):
                    filtered_docs.append(doc)
        docs = filtered_docs

        # 调试：打印检索到的文档数量和内容摘要（服务端可见）
        print(f"\n[RAG Debug] 检索问题: '{text}'")
        print(f"[RAG Debug] 检索到 {len(docs)} 个相关片段")
        if docs:
            for i, doc in enumerate(docs, 1):
                preview = doc.page_content.replace('\n', ' ')[:150]
                print(f"[RAG Debug] 片段 {i}: {preview}...")
        else:
            print("[RAG Debug] 未检索到任何相关知识")

        # 2. 构建上下文
        context = "\n\n".join(doc.page_content for doc in docs)

        # 3. 构建提示词
        prompt_text = f"""请严格根据以下知识库内容回答问题。

        - 仅当知识库内容中**明确提及**与问题直接相关的信息时，才据此回答。
        - 如果知识库内容中**未提及**问题中的关键实体（如事件、时间、人物、机构等），或内容明显无关，请回答：
          “根据提供的信息，我无法回答这个问题。”
        - **不要从无关文本中推测、联想或拼凑答案。**
        - **不要使用你自身的知识补充信息。**

        知识库内容：
        {context}

        用户问题：{text}
        """

        # 4. 流式生成回答
        for chunk in local_chat_model.stream(prompt_text):
            chunk_content = chunk.content
            content += chunk_content
            yield chunk_content

        # 5. 保存对话到数据库
        with get_db_cursor() as cursor:
            if cursor:
                try:
                    cursor.execute(
                        "INSERT INTO chatcontent (subjectid, text, name) VALUES (%s, %s, %s)",
                        (subjectid, text, 'user')
                    )
                    cursor.execute(
                        "INSERT INTO chatcontent (subjectid, text, name) VALUES (%s, %s, %s)",
                        (subjectid, content, 'ai')
                    )
                    print(f"[DB] 对话已保存，subjectid: {subjectid}")
                except Error as e:
                    print(f"[DB Error] 保存对话失败: {e}")

    except Exception as e:
        error_msg = f"||流式回答异常: {str(e)}"
        print(f"[Error] 流式回答错误: {e}")
        yield error_msg


@app.get("/chat")
async def chat(text: str):
    """非流式对话接口，带RAG增强"""
    ai_content = llm(text)
    return {"code": 2000, "content": ai_content}


@app.get("/stream")
async def stream(text: str, subjectid: int):
    """流式对话接口，带RAG增强"""
    # 如果subjectid为0，生成新的对话主题
    if subjectid == 0:
        try:
            # 使用本地模型生成对话主题（不使用RAG）
            title = llm_without_rag(
                f"用户的对话内容是:{text},请帮我生成一个对话主题,要求只返回主题的文字,不要返回其他任何内容"
            )

            with get_db_cursor() as cursor:
                if cursor:
                    sql = "INSERT INTO subject (title) VALUES (%s)"
                    cursor.execute(sql, (title,))
                    subjectid = cursor.lastrowid
                    print(f"新创建对话主题，subjectid: {subjectid}")
                else:
                    # 数据库连接失败时使用时间戳作为临时ID
                    subjectid = int(time.time())
                    print(f"数据库连接失败，使用临时subjectid: {subjectid}")
        except Exception as e:
            subjectid = int(time.time())
            print(f"生成对话主题错误: {e}, 使用临时subjectid: {subjectid}")

    return StreamingResponse(llm_stream(text, subjectid), media_type="text/plain")


@app.get("/get_subject")
async def get_subject():
    """获取所有对话主题，最多返回20条最新记录"""
    try:
        # 正确使用上下文管理器获取游标
        with get_db_cursor() as cursor:
            if not cursor:
                return {"code": 500, "message": "数据库连接失败", "data": []}

            try:
                # 尝试按创建时间倒序查询（最新的在前），最多20条
                sql = "SELECT * FROM subject ORDER BY create_time DESC LIMIT 0, 20"
                cursor.execute(sql)
                subjects = cursor.fetchall()
                print(f"成功查询到{len(subjects)}条对话主题")
                return {"code": 0, "message": "查询成功", "data": subjects}
            except Error as e:
                # 如果create_time字段不存在，使用id排序
                if "Unknown column 'create_time'" in str(e):
                    sql = "SELECT * FROM subject ORDER BY id DESC LIMIT 0, 20"
                    cursor.execute(sql)
                    subjects = cursor.fetchall()
                    return {"code": 0, "message": "查询成功", "data": subjects}
                else:
                    print(f"查询主题失败: {str(e)}")
                    return {"code": 500, "message": f"查询失败: {str(e)}", "data": []}
    except Exception as e:
        print(f"get_subject接口异常: {str(e)}")
        return {"code": 500, "message": f"服务器异常: {str(e)}", "data": []}


@app.get("/get_chatcontent_at_subjectid")
def get_chatcontent_at_subjectid(subjectid: int):
    """根据subjectid获取对应的聊天内容，最多返回10条记录"""
    # 验证输入参数
    if not isinstance(subjectid, int) or subjectid <= 0:
        return {"code": 400, "message": "无效的subjectid", "data": []}

    try:
        # 正确使用上下文管理器获取游标
        with get_db_cursor() as cursor:
            if not cursor:
                return {"code": 500, "message": "数据库连接失败", "data": []}

            try:
                # 使用参数化查询防止SQL注入，最多返回10条
                sql = "SELECT * FROM chatcontent WHERE subjectid = %s ORDER BY create_time ASC LIMIT 0, 10"
                cursor.execute(sql, (subjectid,))
                chat_contents = cursor.fetchall()
                print(f"成功查询到subjectid={subjectid}的{len(chat_contents)}条聊天记录")
                return {"code": 0, "message": "查询成功", "data": chat_contents}
            except Error as e:
                # 如果create_time字段不存在，使用id排序
                if "Unknown column 'create_time'" in str(e):
                    sql = "SELECT * FROM chatcontent WHERE subjectid = %s ORDER BY id ASC LIMIT 0, 10"
                    cursor.execute(sql, (subjectid,))
                    chat_contents = cursor.fetchall()
                    return {"code": 0, "message": "查询成功", "data": chat_contents}
                else:
                    print(f"查询聊天内容失败: {str(e)}")
                    return {"code": 500, "message": f"查询失败: {str(e)}", "data": []}
    except Exception as e:
        print(f"get_chatcontent_at_subjectid接口异常: {str(e)}")
        return {"code": 500, "message": f"服务器异常: {str(e)}", "data": []}


if __name__ == "__main__":
    # FastAPI服务使用8001端口
    print(f"FastAPI服务将在 {FASTAPI_PORT} 端口启动")
    print(f"本地大模型连接地址: http://{WSL_IP}:{LOCAL_LLM_PORT}/v1")
    uvicorn.run(app, host="0.0.0.0", port=FASTAPI_PORT)

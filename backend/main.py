import hashlib
import os
import re
import time
import uuid
from contextlib import contextmanager

import pymysql
import requests
import uvicorn
from fastapi import FastAPI, File, Header, Query, Request, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from fastapi.staticfiles import StaticFiles
from langchain_community.document_loaders import TextLoader
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_openai import ChatOpenAI
from langchain.text_splitter import RecursiveCharacterTextSplitter
from pydantic import BaseModel
from pymysql import Error

LOCAL_LLM_PORT = 8000
FASTAPI_PORT = 8001
WSL_IP = "localhost"

def _load_env_file(path: str = None) -> None:
    """读取 backend/.env(已被 gitignore)设置环境变量;已存在的环境变量优先。仅依赖标准库。"""
    base = os.path.dirname(os.path.abspath(__file__))
    env_path = path or os.path.join(base, ".env")
    if not os.path.exists(env_path):
        return
    with open(env_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, _, value = line.partition("=")
            key = key.strip()
            value = value.strip().strip('"').strip("'")
            if key and key not in os.environ:
                os.environ[key] = value


_load_env_file()

# 数据库配置从环境变量读取,避免在仓库里写死密码(密码默认清空,实际值在 backend/.env)
DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "user": os.getenv("DB_USER", "root"),
    "password": os.getenv("DB_PASSWORD", ""),
    "database": os.getenv("DB_NAME", "rag_project"),
    "port": int(os.getenv("DB_PORT", "3306")),
    "charset": "utf8mb4",
}

STATIC_DIR = "static"
UPLOADS_DIR = "uploads"
AVATAR_UPLOAD_DIR = os.path.join(UPLOADS_DIR, "avatars")
KNOWLEDGE_PATH = "D:/workspace/CV_project/HealthNavigator/backend/medical_knowledge.txt"
EMBEDDING_MODEL_PATH = "D:/workspace/CV_project/HealthNavigator/backend/FlagEmbedding"
LLM_MODEL_PATH = "/mnt/d/workspace/model/v3-DeepSeek-R1-Distill-Qwen-1.5B"
FAISS_INDEX_PATH = "faiss_index" 
DEFAULT_SUBJECT_TITLE = "健康咨询"
MAX_SUBJECT_TITLE_LENGTH = 12
TITLE_SUFFIX_PATTERNS = [
    r"(需要注意什么|需要注意哪些|要注意什么|要注意哪些)$",
    r"(怎么办|怎么处理|怎么治疗|如何处理|如何治疗)$",
    r"(吃什么药|用什么药)$",
    r"(严重吗|正常吗|会传染吗|是什么原因)$",
]

os.makedirs(STATIC_DIR, exist_ok=True)
os.makedirs(AVATAR_UPLOAD_DIR, exist_ok=True)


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


def encrypt_password(password: str) -> str:
    sha256 = hashlib.sha256()
    sha256.update(password.encode("utf-8"))
    return sha256.hexdigest()


@contextmanager
def get_db_cursor():
    conn = None
    cursor = None
    try:
        conn = pymysql.connect(
            host=DB_CONFIG["host"],
            user=DB_CONFIG["user"],
            password=DB_CONFIG["password"],
            database=DB_CONFIG["database"],
            port=DB_CONFIG["port"],
            charset=DB_CONFIG["charset"],
            cursorclass=pymysql.cursors.DictCursor,
        )
        cursor = conn.cursor()
        yield cursor
        conn.commit()
    except Error as exc:
        if conn:
            conn.rollback()
        print(f"[DB Error] {exc}")
        yield None
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()


def init_rag_components():
    if not os.path.exists(KNOWLEDGE_PATH):
        raise FileNotFoundError(f"知识库文件不存在: {KNOWLEDGE_PATH}")

    chat_model = ChatOpenAI(
        api_key="none",
        base_url=f"http://{WSL_IP}:{LOCAL_LLM_PORT}/v1",
        model=LLM_MODEL_PATH,
        temperature=0.3,
        timeout=60,
    )

    try:
        embed_model = HuggingFaceEmbeddings(
            model_name=EMBEDDING_MODEL_PATH,
            model_kwargs={"device": "cuda"},
            encode_kwargs={"normalize_embeddings": True},
        )
    except Exception:
        embed_model = HuggingFaceEmbeddings(
            model_name=EMBEDDING_MODEL_PATH,
            model_kwargs={"device": "cpu"},
            encode_kwargs={"normalize_embeddings": True},
        )

    # ✅ 先尝试加载已有索引
    if os.path.exists(FAISS_INDEX_PATH) and os.path.exists(os.path.join(FAISS_INDEX_PATH, "index.faiss")):
        try:
            db = FAISS.load_local(
                FAISS_INDEX_PATH, 
                embed_model, 
                allow_dangerous_deserialization=True
            )
            print(f"[FAISS] 成功加载已有索引，路径: {FAISS_INDEX_PATH}")
        except Exception as e:
            print(f"[FAISS] 加载索引失败: {e}，将重新构建")
            db = None
    else:
        print(f"[FAISS] 未找到索引，将重新构建")
        db = None
    
    # 如果没有加载成功，重新构建
    if db is None:
        print("[FAISS] 开始构建索引...")
        loader = TextLoader(KNOWLEDGE_PATH, encoding="utf-8")
        documents = loader.load()
        text_splitter = RecursiveCharacterTextSplitter(chunk_size=300, chunk_overlap=50)
        chunks = text_splitter.split_documents(documents)
        db = FAISS.from_documents(chunks, embed_model)
        db.save_local(FAISS_INDEX_PATH)
        print(f"[FAISS] 索引已保存到 {FAISS_INDEX_PATH}")

    # 检查模型服务
    try:
        response = requests.get(f"http://{WSL_IP}:{LOCAL_LLM_PORT}/v1/models", timeout=10)
        if response.status_code != 200:
            print(f"[LLM Warning] 模型服务状态异常: {response.status_code}")
    except requests.exceptions.RequestException as exc:
        print(f"[LLM Warning] 无法连接模型服务: {exc}")

    return chat_model, db


local_chat_model, vectorstore = init_rag_components()


def clean_model_output(text: str) -> str:
    if not text:
        return ""
    cleaned = text.replace("<think>", "").replace("</think>", "")
    cleaned = re.sub(r"```.*?```", "", cleaned, flags=re.S)
    cleaned = cleaned.replace("\r", "")
    cleaned = re.sub(r"\n{3,}", "\n\n", cleaned)
    return cleaned.strip()


def clean_subject_title(text: str) -> str:
    title = clean_model_output(text)
    title = title.splitlines()[0] if title else ""
    title = title.replace('"', "").replace("'", "")
    title = re.sub(r"[，,]", " ", title)
    title = re.sub(r"[：:。！？!?\(\)\[\]【】]+", "", title)
    title = re.sub(r"\s+", "", title)
    for pattern in TITLE_SUFFIX_PATTERNS:
        title = re.sub(pattern, "", title)
    title = re.sub(r"[：:。！？!?,，、\-\s]+$", "", title)
    if not title:
        return DEFAULT_SUBJECT_TITLE
    return title[:MAX_SUBJECT_TITLE_LENGTH]


def build_subject_title_from_text(user_text: str) -> str:
    title = clean_model_output(user_text)
    title = title.splitlines()[0] if title else ""
    title = re.sub(r"^[我这最近这段时间这两天这几天]+", "", title)
    title = re.sub(r"[？?。！!；;：:]", "", title)
    title = re.sub(r"\s+", "", title)
    for pattern in TITLE_SUFFIX_PATTERNS:
        title = re.sub(pattern, "", title)
    title = re.sub(r"^(请问|想问一下|咨询一下)", "", title)
    title = title.strip("，,、- ")
    if not title:
        return DEFAULT_SUBJECT_TITLE
    return title[:MAX_SUBJECT_TITLE_LENGTH]


def retrieve_context(question: str):
    # ✅ 使用 vectorstore.similarity_search_with_score
    docs_with_scores = vectorstore.similarity_search_with_score(question, k=4)
    
    SIMILARITY_THRESHOLD = 0.5
    
    filtered_docs = []
    for doc, score in docs_with_scores:
        # 将 L2 距离转换为相似度（0-1之间）
        similarity = 1 / (1 + score)
        print(f"[RAG Debug] doc_score={score:.4f}, similarity={similarity:.4f}")
        
        if similarity >= SIMILARITY_THRESHOLD:
            filtered_docs.append(doc)
        else:
            print(f"[RAG Debug] 文档相似度 {similarity:.4f} 低于阈值，已过滤")
    
    if not filtered_docs:
        print("[RAG Debug] 没有相关文档，将触发保护机制")
        return [], ""
    
    context = "\n\n".join(doc.page_content for doc in filtered_docs)
    return filtered_docs, context


def build_answer_prompt(context: str, question: str) -> str:
    if not context.strip():
        return (
            "你是一个医疗健康问答助手。\n"
            "当前知识库没有检索到和问题直接相关的内容。\n"
            "请只返回这句话：根据提供的知识库内容，我无法直接回答这个问题，建议补充更具体的症状、持续时间和伴随表现，或及时线下就医。\n"
        )

    return f"""你是一个严谨的医疗健康问答助手。

请严格根据下面给出的知识库内容回答用户问题，遵守以下规则：
1. 只允许使用知识库内容作答。
2. 如果知识库内容和问题不直接相关，只能回答“根据提供的知识库内容，我无法直接回答这个问题，建议补充更具体的症状、持续时间和伴随表现，或及时线下就医。”
3. 不要输出思考过程，不要输出 <think> 或 </think>。
4. 回答要简洁、清楚，优先给出注意事项和是否需要就医的建议。

知识库内容：
{context}

用户问题：
{question}
"""


def llm_without_rag(text: str) -> str:
    try:
        result = local_chat_model.invoke(text)
        return result.content
    except Exception as exc:
        print(f"[LLM Direct Error] {exc}")
        return ""


def generate_subject_title(user_text: str) -> str:
    fallback_title = build_subject_title_from_text(user_text)
    if fallback_title != DEFAULT_SUBJECT_TITLE:
        return fallback_title

    prompt = (
        "请根据用户这句话生成一个简短的中文对话标题。\n"
        f"用户原话：{user_text}\n"
        "要求：\n"
        "1. 不超过12个字。\n"
        "2. 只返回标题文本。\n"
        "3. 不要解释，不要换行，不要标点，不要输出思考过程。\n"
    )
    raw_title = llm_without_rag(prompt)
    title = clean_subject_title(raw_title)
    if title == DEFAULT_SUBJECT_TITLE:
        return fallback_title
    if len(title) >= MAX_SUBJECT_TITLE_LENGTH and any(keyword in title for keyword in ("注意", "怎么", "什么", "是否")):
        return fallback_title
    if len(title) < 3 and fallback_title != DEFAULT_SUBJECT_TITLE:
        return fallback_title
    return title or fallback_title


def llm(question: str) -> str:
    try:
        docs, context = retrieve_context(question)
        print(f"[RAG Debug] question={question}")
        print(f"[RAG Debug] docs={len(docs)}")
        for index, doc in enumerate(docs, start=1):
            preview = doc.page_content.replace("\n", " ")[:120]
            print(f"[RAG Debug] doc_{index}={preview}")

        prompt = build_answer_prompt(context, question)
        result = local_chat_model.invoke(prompt)
        return clean_model_output(result.content)
    except Exception as exc:
        print(f"[LLM Error] {exc}")
        return f"模型调用失败: {exc}"


def llm_stream(question: str, subjectid: int):
    try:
        yield f"{subjectid}||"

        docs, context = retrieve_context(question)
        print(f"[RAG Debug] question={question}")
        print(f"[RAG Debug] docs={len(docs)}")
        for index, doc in enumerate(docs, start=1):
            preview = doc.page_content.replace("\n", " ")[:120]
            print(f"[RAG Debug] doc_{index}={preview}")

        prompt = build_answer_prompt(context, question)
        full_content = ""

        for chunk in local_chat_model.stream(prompt):
            piece = clean_model_output(chunk.content)
            if not piece:
                continue
            full_content += piece
            yield piece

        full_content = clean_model_output(full_content)

        with get_db_cursor() as cursor:
            if cursor:
                try:
                    cursor.execute(
                        "INSERT INTO chatcontent (subjectid, text, name) VALUES (%s, %s, %s)",
                        (subjectid, question, "user"),
                    )
                    cursor.execute(
                        "INSERT INTO chatcontent (subjectid, text, name) VALUES (%s, %s, %s)",
                        (subjectid, full_content, "ai"),
                    )
                    print(f"[DB] 对话已保存, subjectid={subjectid}")
                except Error as exc:
                    print(f"[DB Error] 保存对话失败: {exc}")
    except Exception as exc:
        print(f"[Stream Error] {exc}")
        yield f"||流式回答异常: {exc}"


app = FastAPI(title="综合API服务", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")
app.mount("/uploads", StaticFiles(directory=UPLOADS_DIR), name="uploads")


@app.post("/api/register")
def register(data: RegisterRequest):
    if len(data.phone) != 11:
        return {"code": 1003, "message": "请输入11位手机号"}
    if len(data.password) < 6:
        return {"code": 1004, "message": "密码至少6位"}
    if data.password != data.confirm_password:
        return {"code": 1005, "message": "两次密码不一致"}

    try:
        with get_db_cursor() as cursor:
            if not cursor:
                return {"code": 500, "message": "数据库连接失败"}

            cursor.execute("SELECT id FROM count_password WHERE phone = %s", (data.phone,))
            if cursor.fetchone():
                return {"code": 2001, "message": "该手机号已注册"}

            username = f"用户{data.phone[-4:]}"
            encrypted_password = encrypt_password(data.password)
            cursor.execute(
                "INSERT INTO count_password (phone, password, username) VALUES (%s, %s, %s)",
                (data.phone, encrypted_password, username),
            )
            return {"code": 0, "message": "注册成功"}
    except Exception as exc:
        print(f"[Register Error] {exc}")
        return {"code": 500, "message": "服务器错误"}


@app.post("/api/login")
def login(data: LoginRequest):
    try:
        with get_db_cursor() as cursor:
            if not cursor:
                return {"code": 500, "message": "数据库连接失败"}

            cursor.execute("SELECT * FROM count_password WHERE phone = %s", (data.phone,))
            user = cursor.fetchone()
            if not user:
                return {"code": 1001, "message": "手机号不存在，请注册"}

            if user["password"] != encrypt_password(data.password):
                return {"code": 1002, "message": "密码错误"}

            token = str(uuid.uuid4())
            cursor.execute("UPDATE count_password SET token = %s WHERE id = %s", (token, user["id"]))

            return {
                "code": 0,
                "message": "登录成功",
                "data": {
                    "token": token,
                    "userInfo": {
                        "id": user["id"],
                        "phone": user["phone"],
                        "username": user["username"],
                        "avatar": user.get("avatar", ""),
                    },
                },
            }
    except Exception as exc:
        print(f"[Login Error] {exc}")
        return {"code": 500, "message": "服务器错误"}


def extract_token(authorization: str = None) -> str:
    """从 Authorization 请求头解析 token(支持 'Bearer xxx' 前缀)。"""
    if not authorization:
        return ""
    if authorization.lower().startswith("bearer "):
        return authorization[7:].strip()
    return authorization.strip()


@app.get("/api/check-token")
def check_token(authorization: str = Header(None, alias="Authorization")):
    token = extract_token(authorization)
    if not token:
        return {"code": 401, "message": "token缺失"}
    try:
        with get_db_cursor() as cursor:
            if not cursor:
                return {"code": 500, "message": "数据库连接失败"}

            cursor.execute("SELECT * FROM count_password WHERE token = %s", (token,))
            user = cursor.fetchone()
            if not user:
                return {"code": 401, "message": "token无效或已过期"}

            return {
                "code": 0,
                "message": "token有效",
                "data": {
                    "userInfo": {
                        "id": user["id"],
                        "phone": user["phone"],
                        "username": user["username"],
                        "avatar": user.get("avatar", ""),
                    }
                },
            }
    except Exception as exc:
        print(f"[Token Error] {exc}")
        return {"code": 500, "message": "服务器错误"}


@app.post("/api/upload-avatar")
async def upload_avatar(request: Request, file: UploadFile = File(...), authorization: str = Header(None, alias="Authorization")):
    token = extract_token(authorization)
    if not token:
        return {"code": 401, "message": "token缺失"}

    allowed_types = {"image/jpeg", "image/png", "image/gif"}
    if file.content_type not in allowed_types:
        return {"code": 400, "message": "仅支持 JPG、PNG、GIF 格式图片"}

    try:
        with get_db_cursor() as cursor:
            if not cursor:
                return {"code": 500, "message": "数据库连接失败"}

            cursor.execute("SELECT * FROM count_password WHERE token = %s", (token,))
            user = cursor.fetchone()
            if not user:
                return {"code": 401, "message": "token无效或已过期"}

            file_ext = file.filename.split(".")[-1] if "." in file.filename else "jpg"
            filename = f"avatar_{user['id']}_{int(time.time())}.{file_ext}"
            file_path = os.path.join(AVATAR_UPLOAD_DIR, filename)

            with open(file_path, "wb") as output:
                output.write(await file.read())

            avatar_url = str(request.base_url).rstrip("/") + f"/uploads/avatars/{filename}"
            cursor.execute("UPDATE count_password SET avatar = %s WHERE id = %s", (avatar_url, user["id"]))

            return {
                "code": 0,
                "message": "头像上传成功",
                "data": {
                    "avatar_url": avatar_url,
                    "userInfo": {
                        "id": user["id"],
                        "username": user["username"],
                        "avatar": avatar_url,
                    },
                },
            }
    except Exception as exc:
        print(f"[Upload Avatar Error] {exc}")
        return {"code": 500, "message": "服务器错误"}


@app.get("/test1")
def test1():
    return {"code": 200, "msg": "测试成功", "data": {"message": "Hello, World!"}}


@app.get("/test2")
def test2(count: int, chat_text: str):
    print(count, chat_text)
    return {"code": 200, "msg": "测试成功", "data": {"message": "Hello, World!"}}


@app.post("/test3")
def test3(data: Mydata):
    print("test3", data)
    return {"code": 200, "msg": "测试成功", "data": {"message": "Hello, World!"}}


@app.post("/test4")
async def test4(request: Request, img1: UploadFile):
    file_path = os.path.join(STATIC_DIR, img1.filename)
    with open(file_path, "wb") as output:
        output.write(await img1.read())
    return {
        "code": 200,
        "msg": "文件上传成功",
        "data": {"img": str(request.base_url).rstrip("/") + f"/static/{img1.filename}"},
    }


@app.get("/chat")
async def chat(text: str):
    return {"code": 2000, "content": llm(text)}


@app.get("/stream")
async def stream(text: str, subjectid: int):
    if subjectid == 0:
        try:
            title = generate_subject_title(text)
            with get_db_cursor() as cursor:
                if cursor:
                    cursor.execute("INSERT INTO subject (title) VALUES (%s)", (title,))
                    subjectid = cursor.lastrowid
                else:
                    subjectid = int(time.time())
        except Exception as exc:
            print(f"[Subject Error] {exc}")
            subjectid = int(time.time())

    return StreamingResponse(llm_stream(text, subjectid), media_type="text/plain")


@app.get("/get_subject")
async def get_subject():
    try:
        with get_db_cursor() as cursor:
            if not cursor:
                return {"code": 500, "message": "数据库连接失败", "data": []}

            try:
                cursor.execute("SELECT * FROM subject ORDER BY create_time DESC LIMIT 0, 20")
            except Error as exc:
                if "Unknown column 'create_time'" in str(exc):
                    cursor.execute("SELECT * FROM subject ORDER BY id DESC LIMIT 0, 20")
                else:
                    raise

            return {"code": 0, "message": "查询成功", "data": cursor.fetchall()}
    except Exception as exc:
        print(f"[Get Subject Error] {exc}")
        return {"code": 500, "message": f"服务器异常: {exc}", "data": []}


@app.get("/get_chatcontent_at_subjectid")
def get_chatcontent_at_subjectid(subjectid: int):
    if subjectid <= 0:
        return {"code": 400, "message": "无效的subjectid", "data": []}

    try:
        with get_db_cursor() as cursor:
            if not cursor:
                return {"code": 500, "message": "数据库连接失败", "data": []}

            try:
                cursor.execute(
                    "SELECT * FROM chatcontent WHERE subjectid = %s ORDER BY create_time ASC LIMIT 0, 50",
                    (subjectid,),
                )
            except Error as exc:
                if "Unknown column 'create_time'" in str(exc):
                    cursor.execute(
                        "SELECT * FROM chatcontent WHERE subjectid = %s ORDER BY id ASC LIMIT 0, 50",
                        (subjectid,),
                    )
                else:
                    raise

            return {"code": 0, "message": "查询成功", "data": cursor.fetchall()}
    except Exception as exc:
        print(f"[Get Chat Error] {exc}")
        return {"code": 500, "message": f"服务器异常: {exc}", "data": []}


if __name__ == "__main__":
    print(f"FastAPI 服务将在 {FASTAPI_PORT} 端口启动")
    print(f"本地大模型地址: http://{WSL_IP}:{LOCAL_LLM_PORT}/v1")
    uvicorn.run(app, host="0.0.0.0", port=FASTAPI_PORT)

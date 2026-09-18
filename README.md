# HealthNavigator

智慧健康助理，一个基于 RAG 的移动端医疗健康咨询应用。项目采用 UniApp 前端、FastAPI 后端、MySQL 持久化，以及本地大模型推理服务（DeepSeek-R1-1.5B via vLLM）。

## 项目概览

- 前端：UniApp（Vue 3），面向手机端使用
- 后端：FastAPI，单文件入口在 `backend/main.py`
- 检索：`bge-large-zh-v1.5` 本地向量化 + `FAISS`
- 大模型：WSL 中运行的 vLLM OpenAI 兼容接口
- 数据库：MySQL，保存用户、会话主题、聊天记录

## 当前目录结构

```text
HealthNavigator/
├─ backend/                     FastAPI 后端
│  ├─ main.py                   后端入口
│  ├─ requirements.txt          后端依赖
│  └─ medical_knowledge.txt     医疗知识库
├─ frontend/                    UniApp 前端
│  ├─ pages/                    页面
│  ├─ static/                   静态资源
│  ├─ pages.json                路由配置
│  └─ manifest.json             UniApp 配置
├─ training/                    微调数据与脚本
├─ docs/                        项目文档
├─ AGENTS.md
└─ README.md
```

本地模型权重不放在仓库内，统一存放在 `D:/workspace/model/`（如 `bge-large-zh-v1.5/`、`v3-DeepSeek-R1-Distill-Qwen-1.5B/`），后端通过绝对路径加载。

## 运行环境

### Python 环境

项目当前使用 Conda 环境：

```bash
conda activate health_navigator
```

已知环境路径：

```text
D:\DevelopmentTools\anaconda3\envs\health_navigator
```

### 基础要求

- Python 3.10+
- MySQL 8.0+
- WSL2
- CUDA 11.8+（如果希望模型侧使用 GPU）
- HBuilderX（推荐用于 UniApp 调试）

## 技术架构

```text
UniApp App
   ↓
FastAPI Backend
   ├─ 用户注册 / 登录 / Token 校验
   ├─ 问诊流式接口 /stream
   ├─ 聊天记录与主题管理
   └─ 头像上传
   ↓
RAG Pipeline
   ├─ bge-large-zh-v1.5
   ├─ FAISS Top-K 检索
   ├─ LangChain Prompt 构造
   └─ vLLM 本地模型服务
   ↓
MySQL
```

## 数据库准备

### 1. 创建数据库

```sql
CREATE DATABASE rag_project CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci;
USE rag_project;
```

### 2. 创建数据表

```sql
CREATE TABLE count_password (
    id INT PRIMARY KEY AUTO_INCREMENT,
    phone VARCHAR(20) NOT NULL,
    password VARCHAR(255) NOT NULL,
    username VARCHAR(50),
    avatar VARCHAR(255),
    token VARCHAR(255)
);

CREATE TABLE subject (
    id INT PRIMARY KEY AUTO_INCREMENT,
    title VARCHAR(255),
    create_time DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE chatcontent (
    id INT PRIMARY KEY AUTO_INCREMENT,
    subjectid INT,
    text TEXT,
    name VARCHAR(20),
    create_time DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

### 3. 后端数据库配置

数据库参数不再写死在代码里，统一从环境变量读取。后端启动时会自动加载 `backend/.env`（该文件已被 `.gitignore` 忽略，不进入版本库）：

```bash
# backend/.env 示例
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=你的MySQL密码
DB_NAME=rag_project
DB_PORT=3306
```

`main.py` 通过 `os.getenv("DB_...", 默认值)` 读取。若未设置 `DB_PASSWORD` 则默认空值；需要修改时直接编辑 `backend/.env` 即可，无需改动代码。

## 启动模型服务

模型服务运行在 WSL 中，默认端口 `8000`。

### 1. 打开 WSL 终端并激活模型环境

```bash
conda activate vllm1
```

### 2. 启动 vLLM OpenAI 接口

```bash
python3 -m vllm.entrypoints.openai.api_server \
  --model /mnt/d/workspace/model/v3-DeepSeek-R1-Distill-Qwen-1.5B \
  --host 0.0.0.0 \
  --port 8000 \
  --gpu-memory-utilization 0.8 \
  --max-model-len 4096
```

### 3. 验证模型服务

```bash
curl http://localhost:8000/v1/models
```

返回模型列表即表示服务可用。

## 启动后端

### 1. 激活 Python 环境

```bash
conda activate health_navigator
```

### 2. 进入后端目录

```bash
cd D:\workspace\CV_project\HealthNavigator\backend
```

### 3. 安装依赖

推荐直接使用依赖文件：

```bash
pip install -r requirements.txt
```

如果你需要手工安装，当前核心依赖包括：

- fastapi
- uvicorn
- pymysql
- requests
- langchain
- langchain-community
- langchain-openai
- langchain-huggingface
- sentence-transformers
- faiss-cpu

### 4. 启动 FastAPI

```bash
uvicorn main:app --host 0.0.0.0 --port 8001
```

### 5. 验证后端

打开：

```text
http://localhost:8001/docs
```

首次启动会加载嵌入模型和 FAISS 索引，耗时可能较长。

## 启动前端

前端当前是标准 UniApp 项目，推荐使用 HBuilderX 运行。

### 推荐方式：HBuilderX

1. 打开 HBuilderX
2. 导入目录 `frontend/`
3. 运行到浏览器或手机模拟器

### 说明

- 前端当前请求地址写死为 `http://localhost:8001`
- 登录、注册页部分请求使用 `127.0.0.1:8001`
- 如果你在真机、局域网或其他端口调试，需要同步修改前端接口地址

涉及页面包括但不限于：

- `frontend/pages/ai-consult/ai-consult.vue`
- `frontend/pages/login/login.vue`
- `frontend/pages/register/register.vue`
- `frontend/pages/mine/mine.vue`

## 已实现的核心能力

### 前端

- 首页医疗功能导航
- AI 问诊页
- 问诊历史抽屉
- 个人中心
- 头像上传与展示
- 我的问诊 / 求职 / 健康记录页面框架

### 后端

- `POST /api/register` 用户注册
- `POST /api/login` 用户登录
- `GET /api/check-token` token 校验
- `POST /api/upload-avatar` 上传头像
- `GET /chat` 非流式问答
- `GET /stream` 流式问答
- `GET /get_subject` 会话主题列表
- `GET /get_chatcontent_at_subjectid` 会话历史

## RAG 说明

当前后端在 `backend/main.py` 中完成以下流程：

1. 读取 `medical_knowledge.txt`
2. 用 `RecursiveCharacterTextSplitter` 切分文本
3. 使用 `HuggingFaceEmbeddings` 进行向量化
4. 建立 FAISS 向量索引
5. 根据用户问题检索上下文
6. 构造提示词并调用本地模型
7. 流式返回问答结果并保存聊天记录

### 当前实现细节

- 知识库路径：`backend/medical_knowledge.txt`
- 嵌入模型路径：`D:/workspace/model/bge-large-zh-v1.5`
- 模型接口地址：`http://localhost:8000/v1`
- 默认会话标题兜底：`健康咨询`

## 微调相关

项目保留了训练相关目录：

- `training/`
- `LLaMA-Factory/`

如需继续做微调，可参考 `docs/` 中已有记录。常见流程：

```bash
cd LLaMA-Factory
pip install -e ".[torch,metrics]"
llamafactory-cli train ../training/deepseek_lora_sft.yaml
```

## 当前文档

项目文档集中在 `docs/`：

- `docs/technical_doc.md`
- `docs/backend_architecture.md`
- `docs/model_deploy_finetune.md`
- `docs/cmd_wsl_model_deploy.txt`
- `docs/cmd_conda.txt`
- `docs/backend_live_test_issues_2026-06-09.md`

## 常见问题

### 1. 后端启动时报知识库文件不存在

检查以下目录是否存在：

```text
backend/medical_knowledge.txt
D:/workspace/model/bge-large-zh-v1.5/
```

### 2. 后端启动后无法访问模型

检查：

- WSL 中 vLLM 是否正在运行
- `http://localhost:8000/v1/models` 是否可访问

### 3. 前端能打开，但接口报错

大概率是以下问题之一：

- 后端没有启动
- 前端写死的接口地址与当前实际地址不一致
- 手机真机调试时仍在访问 `localhost`

### 4. 首次启动很慢

这是正常现象，原因通常是：

- 嵌入模型首次加载
- FAISS 索引初始化
- 本地大模型服务冷启动

## 推荐启动顺序

```text
1. 启动 MySQL
2. 在 WSL 中启动 vLLM（8000）
3. 在 Windows 中启动 FastAPI（8001）
4. 用 HBuilderX 启动 UniApp 前端
```

## 最近状态说明

当前代码已经完成以下修正：

- 后端 `/chat` 与 `/stream` 统一到同一套 RAG 逻辑
- 去掉了无关的错误检索过滤逻辑
- 会话标题生成改为更稳定的规则优先策略
- AI 与用户默认头像资源已更新

如果你准备继续开发，建议优先关注：

- 前端接口地址抽离成统一配置
- 后端从单文件拆分模块
- 清洗 `medical_knowledge.txt`，提升回答质量

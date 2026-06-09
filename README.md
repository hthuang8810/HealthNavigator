# HealthNavigator 智慧健康助理

基于 RAG（检索增强生成）技术的医疗健康咨询 AI 助手，采用 UniApp 移动端 + FastAPI 后端 + 本地大模型（DeepSeek-R1-1.5B）的全栈架构。

## 技术架构

```
客户端层：UniApp (Vue3) 跨平台移动应用
服务端层：FastAPI (Python) RESTful API
数据层：  MySQL (用户数据/对话记录) + FAISS (向量检索)
AI 层：   DeepSeek-R1-Distill-Qwen-1.5B (vLLM) + FlagEmbedding + LangChain
```

## 环境要求

| 组件 | 要求 |
|------|------|
| Python | 3.10+（推荐使用 Conda 管理） |
| Node.js | 16+（前端开发） |
| MySQL | 8.0+ |
| CUDA | 11.8+（GPU 推理加速） |
| WSL2 | Ubuntu（用于部署 vLLM 模型服务） |
| HBuilderX | UniApp 开发 IDE |

## 项目结构

```
HealthNavigator/
├── backend/                  # FastAPI 后端服务
│   ├── main.py               # 主应用入口
│   ├── FlagEmbedding/        # 本地嵌入模型
│   └── medical_knowledge.txt  # 医疗知识库
├── frontend/                 # UniApp 前端项目
├── training/                 # 模型微调（训练数据、预处理脚本）
│   ├── preprocess_data.py
│   └── data/
├── docs/                     # 项目文档
└── README.md
```

---

## 启动步骤

### 第一步：数据库准备

1. 安装并启动 MySQL 服务

2. 创建数据库和数据表：

```sql
CREATE DATABASE rag_project CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci;

USE rag_project;

-- 用户表
CREATE TABLE count_password (
    id INT PRIMARY KEY AUTO_INCREMENT,
    phone VARCHAR(20) NOT NULL,
    password VARCHAR(255) NOT NULL,
    username VARCHAR(50),
    avatar VARCHAR(255),
    token VARCHAR(255)
);

-- 对话主题表
CREATE TABLE subject (
    id INT PRIMARY KEY AUTO_INCREMENT,
    title VARCHAR(255),
    create_time DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- 聊天内容表
CREATE TABLE chatcontent (
    id INT PRIMARY KEY AUTO_INCREMENT,
    subjectid INT,
    text TEXT,
    name VARCHAR(20),
    create_time DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

3. 确认数据库连接配置（`backend/main.py` 中的 `DB_CONFIG`）：

```python
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "root",
    "database": "rag_project",
    "port": 3306,
    "charset": "utf8mb4"
}
```

> 如果你的 MySQL 用户名/密码不同，请修改此配置。

---

### 第二步：启动大模型服务（WSL 环境）

大模型通过 vLLM 框架在 WSL2 中部署，提供 OpenAI 兼容的 API 接口。

1. 打开 WSL 终端（Ubuntu）

2. 激活 vLLM 环境：

```bash
conda activate vllm1
```

3. 启动 vLLM 模型服务：

```bash
python3 -m vllm.entrypoints.openai.api_server \
    --model /mnt/d/workspace/model/v3-DeepSeek-R1-Distill-Qwen-1.5B \
    --host 0.0.0.0 \
    --port 8000 \
    --gpu-memory-utilization 0.8 \
    --max-model-len 4096
```

4. 验证模型服务是否启动成功：

```bash
curl http://localhost:8000/v1/models
```

> 应返回模型列表 JSON。服务启动需要约 30 秒加载模型权重。

---

### 第三步：启动后端服务（Windows）

1. 打开新的终端窗口，激活 Python 环境：

```bash
conda activate llm_env
```

2. 进入后端目录：

```bash
cd D:\workspace\CV_project\HealthNavigator\backend
```

3. 安装依赖（首次运行）：

```bash
pip install fastapi uvicorn pymysql langchain langchain-community langchain-openai faiss-cpu modelscope
```

4. 启动 FastAPI 服务：

```bash
uvicorn main:app --host 0.0.0.0 --port 8001
```

5. 验证后端服务：

浏览器访问 `http://localhost:8001/docs` 可查看 Swagger API 文档。

> 启动时会自动加载 FlagEmbedding 嵌入模型和 FAISS 向量索引，首次启动可能需要 1-2 分钟。

---

### 第四步：启动前端应用

前端使用 UniApp 框架开发，推荐使用 HBuilderX 进行开发和调试。

**方式一：HBuilderX（推荐）**

1. 打开 HBuilderX
2. 导入项目：文件 → 导入 → 从本地目录导入 → 选择 `frontend/`
3. 运行：运行 → 运行到浏览器 / 运行到手机模拟器

**方式二：命令行**

```bash
cd D:\workspace\CV_project\HealthNavigator\frontend
npm install
npm run dev:h5
```

> 前端默认请求后端地址为 `http://localhost:8001`，如后端部署在其他地址请修改前端请求配置。

---

## 完整启动顺序总结

```
1. 启动 MySQL 服务
2. [WSL] conda activate vllm1 → 启动 vLLM 模型服务 (端口 8000)
3. [Windows] conda activate llm_env → 启动 FastAPI 后端 (端口 8001)
4. [HBuilderX/命令行] 启动前端应用
```

## 端口说明

| 服务 | 端口 | 说明 |
|------|------|------|
| vLLM 大模型服务 | 8000 | WSL 中运行，提供 OpenAI 兼容 API |
| FastAPI 后端 | 8001 | Windows 中运行，处理业务逻辑和 RAG |
| MySQL | 3306 | 数据库服务 |

## 常见问题

**Q: 后端启动报 "知识库文件不存在"**
A: 确认 `backend/medical_knowledge.txt` 文件存在。

**Q: 模型服务连接失败**
A: 检查 WSL 中 vLLM 是否正常运行，确认 Windows 可以访问 `localhost:8000`。

**Q: 数据库连接失败**
A: 确认 MySQL 服务已启动，且 `DB_CONFIG` 中的用户名密码正确。

**Q: GPU 显存不足**
A: 调低 `--gpu-memory-utilization` 参数（如 0.6），或减小 `--max-model-len`。

# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

HealthNavigator (智慧健康助理) — Medical Health Consultation AI Assistant built on RAG technology. Full-stack application with UniApp mobile frontend, FastAPI backend, and local LLM (DeepSeek-R1-1.5B via vLLM).

## Environment

Python虚拟环境：`health_navigator`（路径：D:\DevelopmentTools\anaconda3\envs\health_navigator）

```bash
conda activate health_navigator
```

## Commands

### Backend
```bash
# Run backend server (from backend/)
uvicorn main:app --host 0.0.0.0 --port 8001

# LLM service runs on WSL at port 8000 via vLLM
```

### Frontend
```bash
# Frontend is a UniApp project at frontend/
# Use HBuilderX or UniApp CLI for dev/build
```

### Model Training (LLaMA-Factory)
```bash
# Root LLaMA-Factory/ is gitignored — clone it first:
# git clone https://github.com/hiyouga/LLaMA-Factory.git
cd LLaMA-Factory
pip install -e ".[torch,metrics]"
llamafactory-cli train ../training/deepseek_lora_sft.yaml
```

## Architecture

### RAG Pipeline
```
User Query → bge-large-zh-v1.5 (local, D:/workspace/model/bge-large-zh-v1.5/)
           → FAISS retrieval (top-3, chunk_size=300, overlap=50)
           → LangChain prompt construction
           → DeepSeek-R1-1.5B (vLLM on WSL, port 8000)
           → StreamingResponse to frontend
```

### Backend (backend/main.py)
Single-file FastAPI application handling:
- User auth (phone/password, SHA-256, token-based)
- RAG-enhanced streaming chat (`/stream` endpoint)
- Chat history persistence (MySQL)
- Avatar upload and user profile management

Database: MySQL `rag_project` with tables `count_password`, `subject`, `chatcontent`.

### Frontend (frontend/)
UniApp (Vue 3) cross-platform mobile app. Key pages:
- `pages/ai-consult/` — Main AI consultation with streaming markdown rendering (zero-markdown-view)
- `pages/index/` — Home with navigation to hospital, drug, job modules
- `pages/mine/` — User profile, health records, consultation history

Routing defined in `pages.json`. App config in `manifest.json` (appid: __UNI__B259148).

### Model Fine-tuning (training/)
Custom training data (`training/data/`) and preprocessing script (`training/preprocess_data.py`).  
Training framework (LLaMA-Factory) lives in root `LLaMA-Factory/` (gitignored, clone separately).

## Key API Endpoints

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/api/register` | POST | User registration |
| `/api/login` | POST | User login (returns token) |
| `/api/check-token` | GET | Token validation |
| `/stream` | GET | Streaming RAG chat |
| `/get_subject` | GET | Conversation topics |
| `/get_chatcontent_at_subjectid` | GET | Chat history by topic |

## Knowledge Base

`backend/medical_knowledge.txt` — Medical Q&A dataset used for FAISS vector retrieval. Embedded locally using bge-large-zh-v1.5 (BAAI/bge series).

## Documentation

All docs are in `docs/`:
- `technical_doc.md` — 项目技术文档
- `backend_architecture.md` — 后端架构设计
- `model_deploy_finetune.md` — 模型部署与微调记录
- `cmd_wsl_model_deploy.txt` — WSL模型部署命令
- `cmd_llamafactory.txt` — LLaMA-Factory命令
- `cmd_conda.txt` — Conda环境命令

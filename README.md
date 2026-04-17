# RAG知识库智能体

基于LangChain框架开发的检索增强生成(RAG)知识库智能体项目。

## 项目简介

本项目实现了一个功能完整的RAG知识库系统，支持文档上传、向量化存储、智能检索和问答功能。

## 技术栈

- **编程语言**: Python 3.10+
- **框架**: LangChain
- **LLM**: OpenAI GPT-4/GPT-3.5
- **向量数据库**: ChromaDB
- **Web框架**: FastAPI
- **演示界面**: Streamlit

详细技术选型请参考 [技术选型文档](./技术选型文档.md)。

## 快速开始

### 环境要求

- Python 3.10+
- Git

### 安装步骤

1. 克隆项目
```bash
git clone <repository-url>
cd langchain
```

2. 创建虚拟环境
```bash
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
# 或
.venv\Scripts\activate  # Windows
```

3. 安装依赖
```bash
pip install -r requirements.txt
```

4. 配置环境变量
```bash
cp .env.example .env
# 编辑 .env 文件，填入你的 API Key
```

5. 运行应用
```bash
# 运行 FastAPI 后端
uvicorn src.rag_agent.api.main:app --reload

# 或运行 Streamlit 演示界面
streamlit run src/rag_agent/streamlit_app.py
```

## 项目结构

```
langchain/
├── src/
│   └── rag_agent/          # 主应用包
│       ├── api/            # API 接口
│       ├── core/           # 核心业务逻辑
│       ├── models/         # 数据模型
│       ├── services/       # 服务层
│       └── utils/          # 工具函数
├── data/                   # 数据目录
│   ├── raw/                # 原始文档
│   └── processed/          # 处理后数据
├── tests/                  # 测试
│   ├── unit/               # 单元测试
│   └── integration/        # 集成测试
├── docs/                   # 文档
├── scripts/                # 脚本
├── logs/                   # 日志
├── requirements.txt        # 依赖列表
├── pyproject.toml          # 项目配置
├── .env.example            # 环境变量示例
└── README.md               # 项目说明
```

## 开发指南

详细的开发任务清单请参考 [RAG项目任务清单](./RAG项目任务清单.md)。

## 许可证

MIT License

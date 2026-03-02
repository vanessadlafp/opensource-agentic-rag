# Open-Source Agentic RAG

An **agentic RAG** (Retrieval Augmented Generation) application: an LLM agent that can **reason** (ReAct), **search the web** (DuckDuckGo, arXiv), and **query your own documents** stored in a vector database (OpenSearch). You ask questions in natural language; the agent decides which tools to use and returns an answer.

This project is an **open-sourced version** of the AWS tutorial:

**[Create an agentic RAG application for advanced knowledge discovery with LlamaIndex, and Mistral in Amazon Bedrock](https://aws.amazon.com/blogs/machine-learning/create-an-agentic-rag-application-for-advanced-knowledge-discovery-with-llamaindex-and-mistral-in-amazon-bedrock/)**

It implements the architecture from that post (AgentRunner, AgentWorker, external APIs, optional RAG backends) in a portable form you can run outside of AWS.

---

## What this project does

- **RAG over your documents** — Put PDFs (or other docs) in `data/documents/`. They are embedded and stored in OpenSearch. The agent can query this knowledge base when your question is about internal or technical content.
- **External search** — The agent can call **arXiv** (research papers) and **DuckDuckGo** (web search) when it needs up-to-date or public information.
- **ReAct agent** — A single LLM (Ollama/Mistral by default) reasons step-by-step and chooses which tool to use (knowledge base, arXiv, or DuckDuckGo) for each query.

All of this is configurable (model, embeddings, OpenSearch, agent settings) via config modules and environment variables.

---

## Original tutorial

- **Source:** [AWS Machine Learning Blog](https://aws.amazon.com/blogs/machine-learning/create-an-agentic-rag-application-for-advanced-knowledge-discovery-with-llamaindex-and-mistral-in-amazon-bedrock/)
- **Concepts:** Agentic RAG with LlamaIndex, foundation models, external tools (e.g. GitHub, arXiv, DuckDuckGo), and document/knowledge-base integration (e.g. OpenSearch Serverless or Bedrock Knowledge Bases).

---

## How it works

**Architecture:**

```
You (Jupyter notebook or script)
         │
         ▼
┌─────────────────────────────────────────────────────────┐
│  AgenticRAG (ReAct agent)                                │
│  setup() → index_documents() → create_agent() → chat()   │
└─────────────────────────────┬───────────────────────────┘
                              │
         ┌────────────────────┼────────────────────┐
         ▼                    ▼                    ▼
┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐
│  RAG tool       │  │  arXiv tool     │  │  DuckDuckGo      │
│  (your docs in  │  │  (papers)       │  │  (web search)    │
│   OpenSearch)   │  │                 │  │                 │
└────────┬────────┘  └─────────────────┘  └─────────────────┘
         │
         ▼
┌─────────────────┐
│  OpenSearch     │  ← Vector store (embeddings + metadata)
│  Ollama (LLM)   │  ← Local Mistral (or other model)
└─────────────────┘
```

**Execution flow:**

1. **Setup** — Configure LLM (Ollama) and embedding model (e.g. HuggingFace BGE).
2. **Index** — Load documents from a folder, embed them, and store vectors in OpenSearch.
3. **Create agent** — Build a ReAct agent with three tools: your RAG index, arXiv, and DuckDuckGo.
4. **Chat** — Send a question; the agent decides when to use the knowledge base vs search and returns the answer.

---

## This repository

Portable, open-source implementation you can run **outside of AWS SageMaker**. Uses:

- **LlamaIndex** — Agent, tools, and vector index.
- **Ollama** — Local LLM (e.g. Mistral).
- **OpenSearch** — Vector store for your documents (Docker).
- **Config** — Dataclasses in `config/`; override with `.env` when wired in.

---

## Repository structure

```
opensource-agentic-rag/
├── config/                 # Configuration
│   ├── agent_config.py     # Agent settings (top-k, tool description, max iterations)
│   ├── llm_config.py       # LLM and embedding model settings
│   └── opensearch_config.py
├── data/
│   ├── cache/              # Embedding cache (generated)
│   └── documents/          # Source documents for RAG (e.g. PDFs)
├── scripts/
│   └── health_check.py     # Health check for OpenSearch and Ollama
├── src/
│   ├── agent/              # Agent logic
│   │   └── react_agent.py  # AgenticRAG: setup, index, create_agent, chat
│   ├── utils/
│   │   └── logger.py
│   └── vector_store/       # OpenSearch integration
│       └── opensearch_manager.py
├── .env.example            # Example environment variables
├── docker-compose.yml      # OpenSearch, Ollama, Jupyter app
├── Dockerfile
├── Makefile
├── README.md
└── requirements.txt
```

---

## Getting started

1. **Clone** the repo and copy `.env.example` to `.env`. Adjust variables if needed (see `config/` and `.env.example`).
2. **Start services:** `make up` — builds and runs OpenSearch, Ollama, and the app (Jupyter). Wait for services to be ready; the Makefile will pull the Mistral model.
3. **Open Jupyter Lab** at `http://localhost:8888` (URLs printed by `make up`).
4. **Run the agent** in a notebook:
   - Instantiate `AgenticRAG`, call `setup()`, then `index_documents()` (point to `./data/documents` or your path), then `create_agent()`.
   - Use `chat("Your question here")` to query.

See `config/`, `.env.example`, and `requirements.txt` for full setup. Run `scripts/health_check.py` to verify OpenSearch and Ollama.

---

## License

See the repository license file. The original AWS tutorial and sample code are from Amazon Web Services.

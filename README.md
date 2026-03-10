# Open-Source Agentic RAG

An **agentic RAG** (Retrieval Augmented Generation) application: an LLM agent that can **reason** (ReAct), **search the web** (DuckDuckGo, arXiv), and **query your own documents** stored in a vector database (OpenSearch). You ask questions in natural language; the agent decides which tools to use and returns an answer.

This project is an **open-sourced version** of the AWS tutorial:

**[Create an agentic RAG application for advanced knowledge discovery with LlamaIndex, and Mistral in Amazon Bedrock](https://aws.amazon.com/blogs/machine-learning/create-an-agentic-rag-application-for-advanced-knowledge-discovery-with-llamaindex-and-mistral-in-amazon-bedrock/)**

It implements the architecture from that post (AgentRunner, AgentWorker, external APIs, optional RAG backends) in a portable form you can run outside of AWS.

---

## What this project does

- **RAG over your documents** — Put PDFs (or other docs) in `data/documents/`. They are embedded and stored in OpenSearch. The agent can query this knowledge base when your question is about internal or technical content.
- **External search** — The agent can call **arXiv** (research papers) and **DuckDuckGo** (web search) when it needs up-to-date or public information.
- **ReAct agent** — A single LLM reasons step-by-step and chooses which tool to use (knowledge base, arXiv, or DuckDuckGo) for each query. By default the LLM is **Groq** (e.g. Llama 3.3 70B); you can switch to **Ollama** (local Mistral or other models) via configuration.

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
│  LLM: Groq API  │  ← Default (or Ollama if USE_GROQ=false)
└─────────────────┘
```

**Execution flow:**

1. **Setup** — Configure LLM (Groq by default, or Ollama) and embedding model (e.g. HuggingFace BGE).
2. **Index** — Load documents from a folder, embed them, and store vectors in OpenSearch.
3. **Create agent** — Build a ReAct agent with three tools: your RAG index, arXiv, and DuckDuckGo.
4. **Chat** — Send a question; the agent decides when to use the knowledge base vs search and returns the answer.

---

## This repository

Portable, open-source implementation you can run **outside of AWS SageMaker**. Uses:

- **LlamaIndex** — Agent, tools, and vector index.
- **Groq** — Default LLM via API (e.g. Llama 3.3 70B). Set `USE_GROQ=true` and `GROQ_API_KEY` in `.env`.
- **Ollama** — Optional local LLM (e.g. Mistral). Set `USE_GROQ=false` and uncomment the Ollama service in `docker-compose.yml` if you want to run it in Docker.
- **OpenSearch** — Vector store for your documents (Docker).
- **Config** — Dataclasses in `config/`; override with `.env` when wired in.

---

## Repository structure

```
opensource-agentic-rag/
├── config/                 # Configuration
│   ├── agent_config.py     # Agent settings (top-k, tool description, max iterations)
│   ├── llm_config.py       # LLM (Groq/Ollama) and embedding model settings
│   └── opensearch_config.py
├── data/
│   ├── cache/              # Embedding cache (generated)
│   └── documents/          # Source documents for RAG (e.g. PDFs)
├── notebooks/              # Jupyter notebooks (mounted in Docker; create locally if needed)
├── scripts/
│   └── health_check.py     # Health check for OpenSearch and LLM (Groq or Ollama)
├── src/
│   ├── agent/              # Agent logic
│   │   └── react_agent.py  # AgenticRAG: setup, index_documents, create_agent, chat
│   ├── utils/
│   │   └── logger.py
│   └── vector_store/       # OpenSearch integration
│       └── opensearch_manager.py
├── .env.example            # Example environment variables (copy to .env)
├── docker-compose.yml      # OpenSearch + app (Jupyter); Ollama optional
├── Dockerfile
├── Makefile
├── README.md
└── requirements.txt
```

---

## Getting started

1. **Clone** the repo and copy `.env.example` to `.env`. Set `GROQ_API_KEY` (get one at [console.groq.com](https://console.groq.com)) if using Groq, or set `USE_GROQ=false` and use Ollama. See `config/` and `.env.example` for all options (OpenSearch, embedding model, agent settings, optional `GROQ_MODEL`).
2. **Start services:** `make up` — builds and runs OpenSearch and the app (Jupyter). Ollama is not started by default; the app uses Groq. Wait for services to be ready.
3. **Open Jupyter Lab** at `http://localhost:8888` (URLs printed by `make up`).
4. **Run the agent** in a notebook:
   - Instantiate `AgenticRAG`, call `setup()`, then `index_documents()` (point to `./data/documents` or your path), then `create_agent()`.
   - Use `chat("Your question here")` to query.

**Useful commands:**

- `make health` — Verify OpenSearch and LLM (Groq or Ollama) via `scripts/health_check.py`.
- `make test-groq` — Quick test that Groq API is reachable.
- `make jupyter` — Show OpenSearch and Jupyter URLs and LLM in use.

See `config/`, `.env.example`, and `requirements.txt` for full setup.

---

## License

See the repository license file. The original AWS tutorial and sample code are from Amazon Web Services.

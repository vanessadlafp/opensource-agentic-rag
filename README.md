# Open-Source Agentic RAG

This project is an **open-sourced version** of the AWS tutorial:

**[Create an agentic RAG application for advanced knowledge discovery with LlamaIndex, and Mistral in Amazon Bedrock](https://aws.amazon.com/blogs/machine-learning/create-an-agentic-rag-application-for-advanced-knowledge-discovery-with-llamaindex-and-mistral-in-amazon-bedrock/)**

It implements an agentic Retrieval Augmented Generation (RAG) pipeline for advanced knowledge discovery, inspired by the architecture described in that post (AgentRunner, AgentWorker, external APIs, and optional RAG backends).

## Original tutorial

- **Source:** [AWS Machine Learning Blog](https://aws.amazon.com/blogs/machine-learning/create-an-agentic-rag-application-for-advanced-knowledge-discovery-with-llamaindex-and-mistral-in-amazon-bedrock/)
- **Concepts:** Agentic RAG with LlamaIndex, foundation models, external tools (e.g. GitHub, arXiv, DuckDuckGo), and document/knowledge-base integration (e.g. OpenSearch Serverless or Bedrock Knowledge Bases).

## This repository

This codebase provides a portable, open-source implementation you can run outside of AWS SageMaker, with configurable backends and environment-based configuration.

## Repository structure

```
opensource-agentic-rag/
├── config/                 # Configuration
│   ├── agent_config.py     # Agent settings
│   ├── llm_config.py       # LLM / model settings
│   └── opensearch_config.py
├── data/
│   ├── cache/              # Embedding cache (generated)
│   └── documents/          # Source documents for RAG (e.g. PDFs)
├── scripts/
│   └── health_check.py     # Health check utilities
├── src/
│   ├── agent/              # Agent logic (e.g. ReAct agent)
│   │   └── react_agent.py
│   ├── utils/
│   │   └── logger.py
│   └── vector_store/       # Vector store / OpenSearch integration
│       └── opensearch_manager.py
├── .env.example            # Example environment variables
├── docker-compose.yml
├── Dockerfile
├── Makefile
├── README.md
└── requirements.txt
```

## Getting started

See the project configuration (e.g. `config/`, `.env.example`) and `requirements.txt` for setup. Configure your environment variables in `.env` before running.

## License

See the repository license file. The original AWS tutorial and sample code are from Amazon Web Services.

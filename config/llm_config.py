from dataclasses import dataclass
from typing import Optional

@dataclass
class LLMConfig:
    """LLM configuration settings"""
    
    # Ollama settings
    model_name: str = "mistral"
    base_url: str = "http://localhost:11434"
    request_timeout: float = 120.0
    temperature: float = 0.7
    max_tokens: int = 2048
    
    # Alternative API settings (if not using Ollama)
    api_key: Optional[str] = None
    api_base: Optional[str] = None

@dataclass
class EmbeddingConfig:
    """Embedding model configuration"""
    
    model_name: str = "BAAI/bge-large-en-v1.5"
    embedding_dimension: int = 1024
    batch_size: int = 32
    cache_folder: str = "./data/cache/embeddings"
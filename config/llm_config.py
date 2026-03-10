import os
from dataclasses import dataclass
from typing import Optional

@dataclass
class LLMConfig:
    """LLM configuration for Docker environment"""
    
    model_name: str = None
    base_url: str = None
    request_timeout: float = 120.0
    temperature: float = 0.7
    max_tokens: int = 2048
    
    # Groq settings
    use_groq: bool = False
    groq_api_key: str = None
    groq_model: str = None  # Add this
    
    def __post_init__(self):
        # Check if using Groq
        self.use_groq = os.getenv('USE_GROQ', 'false').lower() == 'true'
        self.groq_api_key = os.getenv('GROQ_API_KEY')
        
        if self.use_groq:
            # Use Groq
            self.groq_model = os.getenv('GROQ_MODEL', 'llama-3.3-70b-versatile')
        else:
            # Use Ollama
            if self.model_name is None:
                self.model_name = os.getenv('OLLAMA_MODEL', 'phi')
            
            if self.base_url is None:
                self.base_url = os.getenv('OLLAMA_BASE_URL', 'http://ollama:11434')

@dataclass
class EmbeddingConfig:
    """Embedding model configuration"""
    
    model_name: str = None
    embedding_dimension: int = 1024
    batch_size: int = 32
    cache_folder: str = "/app/data/cache/embeddings"
    
    def __post_init__(self):
        if self.model_name is None:
            self.model_name = os.getenv('EMBEDDING_MODEL', 'BAAI/bge-large-en-v1.5')
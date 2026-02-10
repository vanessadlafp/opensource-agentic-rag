from dataclasses import dataclass
from typing import List, Optional

@dataclass
class OpenSearchConfig:
    """OpenSearch configuration"""
    
    hosts: List[dict] = None
    index_name: str = "research_papers"
    embedding_dimension: int = 1024
    
    # Connection settings
    use_ssl: bool = False
    verify_certs: bool = False
    http_auth: Optional[tuple] = None
    timeout: int = 30
    
    # Index settings
    number_of_shards: int = 1
    number_of_replicas: int = 0
    
    def __post_init__(self):
        if self.hosts is None:
            self.hosts = [{'host': 'localhost', 'port': 9200}]
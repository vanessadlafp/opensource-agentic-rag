from opensearchpy import OpenSearch
from llama_index.vector_stores.opensearch import OpensearchVectorStore
from config.opensearch_config import OpenSearchConfig
from src.utils.logger import get_logger

logger = get_logger(__name__)

class OpenSearchManager:
    """Manages OpenSearch connection and vector store"""
    
    def __init__(self, config: OpenSearchConfig):
        self.config = config
        self.client = None
        self.vector_store = None
        
    def connect(self) -> OpenSearch:
        """Connect to OpenSearch"""
        try:
            self.client = OpenSearch(
                hosts=self.config.hosts,
                http_auth=self.config.http_auth,
                use_ssl=self.config.use_ssl,
                verify_certs=self.config.verify_certs,
                timeout=self.config.timeout
            )
            
            # Test connection
            info = self.client.info()
            logger.info(f"Connected to OpenSearch: {info['version']['number']}")
            return self.client
            
        except Exception as e:
            logger.error(f"Failed to connect to OpenSearch: {e}")
            raise
    
    def get_vector_store(self) -> OpensearchVectorStore:
        """Get or create vector store"""
        if self.client is None:
            self.connect()
            
        self.vector_store = OpensearchVectorStore(
            client=self.client,
            index_name=self.config.index_name,
            embedding_dimension=self.config.embedding_dimension
        )
        
        logger.info(f"Vector store initialized for index: {self.config.index_name}")
        return self.vector_store
    
    def index_exists(self) -> bool:
        """Check if index exists"""
        return self.client.indices.exists(index=self.config.index_name)
    
    def delete_index(self):
        """Delete the index"""
        if self.index_exists():
            self.client.indices.delete(index=self.config.index_name)
            logger.info(f"Deleted index: {self.config.index_name}")
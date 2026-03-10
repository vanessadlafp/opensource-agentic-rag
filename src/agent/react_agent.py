import os
from llama_index.core import VectorStoreIndex, SimpleDirectoryReader, Settings, StorageContext
from llama_index.llms.ollama import Ollama
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.tools.arxiv import ArxivToolSpec
from llama_index.tools.duckduckgo import DuckDuckGoSearchToolSpec
from llama_index.core.tools import QueryEngineTool
from llama_index.core.agent import ReActAgent

from config.llm_config import LLMConfig, EmbeddingConfig
from config.opensearch_config import OpenSearchConfig
from config.agent_config import AgentConfig
from src.vector_store.opensearch_manager import OpenSearchManager
from src.utils.logger import get_logger

logger = get_logger(__name__)

class AgenticRAG:
    """Main Agentic RAG system"""
    
    def __init__(
        self,
        llm_config: LLMConfig = None,
        embedding_config: EmbeddingConfig = None,
        opensearch_config: OpenSearchConfig = None,
        agent_config: AgentConfig = None
    ):
        self.llm_config = llm_config or LLMConfig()
        self.embedding_config = embedding_config or EmbeddingConfig()
        self.opensearch_config = opensearch_config or OpenSearchConfig()
        self.agent_config = agent_config or AgentConfig()
        
        self.agent = None
        self.index = None

def setup(self):
    """Initialize all components"""
    logger.info("Setting up Agentic RAG system...")
    
    # Setup LLM - check if using Groq
    if self.llm_config.use_groq:
        from llama_index.llms.groq import Groq
        
        if not self.llm_config.groq_api_key:
            raise ValueError("GROQ_API_KEY not found in environment variables")
        
        Settings.llm = Groq(
            model=self.llm_config.groq_model,  # Use from config
            api_key=self.llm_config.groq_api_key,
            temperature=self.llm_config.temperature
        )
        logger.info(f"✅ Using Groq API ({self.llm_config.groq_model})")
    else:
        Settings.llm = Ollama(
            model=self.llm_config.model_name,
            base_url=self.llm_config.base_url,
            request_timeout=self.llm_config.request_timeout,
            temperature=self.llm_config.temperature
        )
        logger.info(f"✅ Using Ollama ({self.llm_config.model_name})")
    
    # Setup embeddings (still local)
    Settings.embed_model = HuggingFaceEmbedding(
        model_name=self.embedding_config.model_name,
        cache_folder=self.embedding_config.cache_folder
    )
    
    logger.info("✅ LLM and embeddings configured")
        
    def index_documents(self, document_path: str = "./data/documents"):
        """Index documents into OpenSearch"""
        logger.info(f"Loading documents from: {document_path}")
        
        # Load documents
        documents = SimpleDirectoryReader(document_path).load_data()
        logger.info(f"Loaded {len(documents)} documents")
        
        # Setup OpenSearch
        opensearch_manager = OpenSearchManager(self.opensearch_config)
        vector_store = opensearch_manager.get_vector_store()
        
        # Create index
        storage_context = StorageContext.from_defaults(vector_store=vector_store)
        self.index = VectorStoreIndex.from_documents(
            documents,
            storage_context=storage_context,
            show_progress=True
        )
        
        logger.info("✅ Documents indexed successfully")
        
    def create_agent(self):
        """Create the ReAct agent with all tools"""
        logger.info("Creating agent with tools...")
        
        # External tools
        arxiv_tool = ArxivToolSpec()
        search_tool = DuckDuckGoSearchToolSpec()
        
        api_tools = arxiv_tool.to_tool_list() + search_tool.to_tool_list()
        
        # RAG tool
        query_engine = self.index.as_query_engine(
            similarity_top_k=self.agent_config.similarity_top_k
        )
        
        rag_tool = QueryEngineTool.from_defaults(
            query_engine,
            name="knowledge_base",
            description=self.agent_config.rag_tool_description
        )
        
        # Create agent
        self.agent = ReActAgent.from_tools(
            tools=api_tools + [rag_tool],
            llm=Settings.llm,
            verbose=self.agent_config.verbose,
            max_iterations=self.agent_config.max_iterations
        )
        
        logger.info("✅ Agent created with all tools")
        
    def chat(self, query: str) -> str:
        """Chat with the agent"""
        if self.agent is None:
            raise ValueError("Agent not initialized. Call create_agent() first.")
        
        response = self.agent.chat(query)
        return str(response)
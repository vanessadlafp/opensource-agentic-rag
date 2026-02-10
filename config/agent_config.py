from dataclasses import dataclass

@dataclass
class AgentConfig:
    """Agent configuration"""
    
    max_iterations: int = 10
    verbose: bool = True
    similarity_top_k: int = 3
    
    # Tool descriptions
    rag_tool_description: str = (
        "Contains research papers and documents about GenAI, AWS services, "
        "machine learning, and cloud computing. Use this for questions about "
        "internal knowledge, technical documentation, and research papers."
    )

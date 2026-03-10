import os
import sys
from opensearchpy import OpenSearch
from rich.console import Console
from rich.table import Table

# Import centralized config
sys.path.append('/app')
from config.llm_config import LLMConfig

console = Console()

def check_opensearch():
    """Check OpenSearch connection"""
    try:
        client = OpenSearch(
            hosts=[{'host': 'opensearch', 'port': 9200}],
            use_ssl=False,
            verify_certs=False,
            timeout=5
        )
        health = client.cluster.health()
        status = health['status']
        
        if status == 'green':
            console.print("✅ OpenSearch: GREEN", style="green")
        elif status == 'yellow':
            console.print("⚠️  OpenSearch: YELLOW", style="yellow")
        else:
            console.print("❌ OpenSearch: RED", style="red")
        
        return status in ['green', 'yellow']
    except Exception as e:
        console.print(f"❌ OpenSearch: {e}", style="red")
        return False

def check_llm():
    """Check LLM (Groq or Ollama)"""
    # Use centralized config
    llm_config = LLMConfig()
    
    try:
        if llm_config.use_groq:
            # Check Groq
            from llama_index.llms.groq import Groq
            
            if not llm_config.groq_api_key:
                console.print("❌ Groq: GROQ_API_KEY not set", style="red")
                return False
            
            console.print(f"Testing Groq API with model: {llm_config.groq_model}")
            
            llm = Groq(
                model=llm_config.groq_model,
                api_key=llm_config.groq_api_key
            )
            response = llm.complete("test")
            console.print(f"✅ Groq: Ready ({llm_config.groq_model})", style="green")
            return True
        else:
            # Check Ollama
            from llama_index.llms.ollama import Ollama
            
            console.print(f"Testing Ollama with model: {llm_config.model_name}")
            
            llm = Ollama(
                model=llm_config.model_name,
                base_url=llm_config.base_url,
                request_timeout=30
            )
            response = llm.complete("test")
            console.print(f"✅ Ollama: Ready ({llm_config.model_name})", style="green")
            return True
            
    except Exception as e:
        console.print(f"❌ LLM: {e}", style="red")
        return False

def main():
    console.print("\\n🏥 Health Check\\n", style="bold blue")
    
    # Show configuration
    llm_config = LLMConfig()
    provider = "Groq API" if llm_config.use_groq else "Ollama (local)"
    console.print(f"LLM Provider: {provider}\\n")
    
    results = {
        "OpenSearch": check_opensearch(),
        "LLM": check_llm()
    }
    
    # Summary
    table = Table(title="\\nHealth Status")
    table.add_column("Service", style="cyan")
    table.add_column("Status", style="magenta")
    
    for service, healthy in results.items():
        status = "✅ Healthy" if healthy else "❌ Unhealthy"
        table.add_row(service, status)
    
    console.print(table)
    
    if all(results.values()):
        console.print("\\n✅ All services healthy!\\n", style="bold green")
        sys.exit(0)
    else:
        console.print("\\n❌ Some services unhealthy\\n", style="bold red")
        sys.exit(1)

if __name__ == "__main__":
    main()
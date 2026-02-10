#!/usr/bin/env python3
"""Health check for all services"""

import sys
import time
from opensearchpy import OpenSearch
from llama_index.llms.ollama import Ollama
from rich.console import Console
from rich.table import Table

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

def check_ollama():
    """Check Ollama connection"""
    try:
        llm = Ollama(
            model="mistral",
            base_url="http://ollama:11434",
            request_timeout=10
        )
        response = llm.complete("test")
        console.print("✅ Ollama: Ready", style="green")
        return True
    except Exception as e:
        console.print(f"❌ Ollama: {e}", style="red")
        return False

def main():
    console.print("\n🏥 Health Check\n", style="bold blue")
    
    results = {
        "OpenSearch": check_opensearch(),
        "Ollama": check_ollama()
    }
    
    # Summary
    table = Table(title="\nHealth Status")
    table.add_column("Service", style="cyan")
    table.add_column("Status", style="magenta")
    
    for service, healthy in results.items():
        status = "✅ Healthy" if healthy else "❌ Unhealthy"
        table.add_row(service, status)
    
    console.print(table)
    
    if all(results.values()):
        console.print("\n✅ All services healthy!\n", style="bold green")
        sys.exit(0)
    else:
        console.print("\n❌ Some services unhealthy\n", style="bold red")
        sys.exit(1)

if __name__ == "__main__":
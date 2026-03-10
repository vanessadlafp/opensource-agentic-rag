.PHONY: help build up down logs shell test clean health

# Default target
help:
	@echo "Available commands:"
	@echo "  make build        - Build all Docker images"
	@echo "  make up           - Start all services"
	@echo "  make down         - Stop all services"
	@echo "  make restart      - Restart all services"
	@echo "  make logs         - View logs"
	@echo "  make shell        - Open shell in app container"
	@echo "  make test         - Run tests"
	@echo "  make clean        - Clean up everything"
	@echo "  make health       - Check service health"
	@echo "  make jupyter      - Show Jupyter URL"

# Build all images
build:
	docker-compose build

# Start all services
up:
	@echo "🚀 Starting services..."
	docker-compose up -d
	@echo "⏳ Waiting for services to be ready..."
	@sleep 10
	@echo ""
	@echo "✅ All services are running!"
	@echo ""
	@make jupyter

# Stop all services
down:
	docker-compose down

# Restart services
restart:
	docker-compose restart

# View logs
logs:
	docker-compose logs -f

# View OpenSearch logs
logs-opensearch:
	docker-compose logs -f opensearch

# View app logs
logs-app:
	docker-compose logs -f app

# Open shell in app container
shell:
	docker-compose exec app bash

# Open Python shell
python:
	docker-compose exec app python

# Run tests
test:
	docker-compose exec app pytest tests/

# Show service URLs
jupyter:
	@echo "🚀 Services are ready!"
	@echo ""
	@echo "📊 OpenSearch: http://localhost:9200"
	@echo "📓 Jupyter Lab: http://localhost:8888"
	@echo "🤖 LLM: Groq API (Mixtral 8x7B)"
	@echo ""

# Clean everything
clean:
	docker-compose down -v
	@echo "Cleaned up all containers and volumes"

# Clean and rebuild
rebuild: clean build up

# Check service health
health:
	@echo "Checking service health..."
	docker-compose exec app python scripts/health_check.py

# Test Groq
test-groq:
	@echo "Testing Groq API..."
	docker-compose exec app python -c "from llama_index.llms.groq import Groq; import os; llm = Groq(model='mixtral-8x7b-32768', api_key=os.getenv('GROQ_API_KEY')); response = llm.complete('Say hello'); print('Response:', response.text)"

# Index documents
index:
	docker-compose exec app python scripts/index_documents.py

# Reset index
reset-index:
	docker-compose exec app python scripts/reset_index.py
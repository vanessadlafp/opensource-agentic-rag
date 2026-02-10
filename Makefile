.PHONY: help build up down logs shell test clean pull-models

# Default target
help:
	@echo "Available commands:"
	@echo "  make build        - Build all Docker images"
	@echo "  make up           - Start all services"
	@echo "  make down         - Stop all services"
	@echo "  make restart      - Restart all services"
	@echo "  make logs         - View logs"
	@echo "  make shell        - Open shell in app container"
	@echo "  make pull-models  - Pull Ollama models"
	@echo "  make test         - Run tests"
	@echo "  make clean        - Clean up everything"
	@echo "  make jupyter      - Show Jupyter URL"

# Build all images
build:
	docker-compose build

# Start all services
up:
	docker-compose up -d
	@echo "Waiting for services to be ready..."
	@sleep 10
	@make pull-models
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

# View specific service logs
logs-opensearch:
	docker-compose logs -f opensearch

logs-ollama:
	docker-compose logs -f ollama

logs-app:
	docker-compose logs -f app

# Open shell in app container
shell:
	docker-compose exec app bash

# Open Python shell
python:
	docker-compose exec app python

# Pull Ollama models
pull-models:
	@echo "Pulling Mistral model..."
	docker-compose exec ollama ollama pull mistral
	@echo "✅ Models ready!"

# Run tests
test:
	docker-compose exec app pytest tests/

# Show Jupyter URL
jupyter:
	@echo "🚀 Services are ready!"
	@echo ""
	@echo "📊 OpenSearch: http://localhost:9200"
	@echo "📈 OpenSearch Dashboards: http://localhost:5601"
	@echo "📓 Jupyter Lab: http://localhost:8888"
	@echo "🦙 Ollama: http://localhost:11434"
	@echo ""

# Clean everything (including volumes)
clean:
	docker-compose down -v
	@echo "Cleaned up all containers and volumes"

# Clean and rebuild
rebuild: clean build up

# Check service health
health:
	@echo "Checking service health..."
	@echo -n "OpenSearch: "
	@curl -s http://localhost:9200/_cluster/health | grep -o '"status":"[^"]*"' || echo "❌ Not ready"
	@echo -n "Ollama: "
	@curl -s http://localhost:11434/api/tags > /dev/null && echo "✅ Ready" || echo "❌ Not ready"

# Index documents
index:
	docker-compose exec app python scripts/index_documents.py

# Reset OpenSearch index
reset-index:
	docker-compose exec app python scripts/reset_index.py
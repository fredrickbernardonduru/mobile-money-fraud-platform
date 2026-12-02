.PHONY: help up down simulate test train serve clean

help:
	@echo "Mobile Money Fraud Platform - Available Commands:"
	@echo "  make up        - Start infrastructure services via Docker Compose"
	@echo "  make down      - Stop infrastructure services"
	@echo "  make simulate  - Run synthetic transaction & fraud event producer"
	@echo "  make train     - Run ML training pipeline"
	@echo "  make serve     - Start real-time FastAPI fraud scoring service"
	@echo "  make test      - Run unit and integration test suite"

up:
	docker-compose up -d

down:
	docker-compose down

simulate:
	python -m simulator.producer

train:
	python -m ml.training.train

serve:
	uvicorn serving.api.main:app --host 0.0.0.0 --port 8000 --reload

test:
	pytest tests/ -v

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +

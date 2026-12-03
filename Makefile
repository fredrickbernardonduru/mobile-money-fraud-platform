
.PHONY: help up down restart ps logs config topics simulate test train serve clean

COMPOSE := docker compose
PROFILE ?= lite
PYTHON := python

help:
	@echo "Mobile Money Fraud Detection Platform"
	@echo ""
	@echo "Infrastructure:"
	@echo "  make up          Start infrastructure"
	@echo "  make up PROFILE=full"
	@echo "  make down        Stop infrastructure"
	@echo "  make restart     Restart infrastructure"
	@echo "  make ps          Show running containers"
	@echo "  make logs        Follow container logs"
	@echo "  make config      Validate Compose configuration"
	@echo "  make topics      Create Kafka topics"
	@echo ""
	@echo "Application:"
	@echo "  make simulate    Start transaction simulator"
	@echo "  make train       Train fraud model"
	@echo "  make serve       Start FastAPI"
	@echo "  make test        Run tests"

up:
	$(COMPOSE) --profile $(PROFILE) up -d

down:
	$(COMPOSE) down

restart:
	$(COMPOSE) restart

ps:
	$(COMPOSE) ps

logs:
	$(COMPOSE) logs -f

config:
	$(COMPOSE) --profile $(PROFILE) config

topics:
	$(COMPOSE) exec kafka /opt/kafka/bin/kafka-topics.sh --bootstrap-server localhost:9092 --create --if-not-exists --topic mobile_money.transactions.raw --partitions 3 --replication-factor 1
	$(COMPOSE) exec kafka /opt/kafka/bin/kafka-topics.sh --bootstrap-server localhost:9092 --create --if-not-exists --topic mobile_money.transactions.dlq --partitions 3 --replication-factor 1

simulate:
	$(PYTHON) -m simulator.producer

train:
	$(PYTHON) -m ml.training.train

serve:
	$(PYTHON) -m uvicorn serving.api.main:app --host 0.0.0.0 --port 8000 --reload

test:
	$(PYTHON) -m pytest tests/ -v

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +

# Mobile Money Fraud Detection Platform

An end-to-end real-time and batch fraud detection architecture tailored for mobile money ecosystems (P2P transfers, cash-in/cash-out agents, merchant payments, and airtime top-ups).

## Architecture Overview

1. **Simulator (`simulator/`)**: Generates realistic mobile money traffic along with injected fraud typologies (SIM swap, agent collusion, smurfing/structuring, account takeover).
2. **Ingestion (`ingestion/`)**: Kafka producers/consumers, Avro/JSON schemas, and Dead Letter Queue (DLQ) handlers.
3. **Processing (`processing/`)**: Medallion lakehouse pipeline (`bronze` -> `silver` -> `gold`) and real-time stream aggregations.
4. **Feature Store (`features/`)**: Unified feature definitions serving both offline training datasets and low-latency Redis online features.
5. **Machine Learning (`ml/`)**: Dataset builders, model training, evaluation metrics (PR-AUC, recall at fixed FPR), SHAP explainability, and model registry.
6. **Real-Time Serving (`serving/`)**: Low-latency FastAPI scoring endpoint combining deterministic business rules with ML model inference.
7. **Orchestration & Analytics (`orchestration/`, `analytics/`)**: Airflow DAGs, dbt transformation models, and BI dashboard definitions.
8. **Monitoring (`monitoring/`)**: Prometheus metrics, Grafana dashboards, and Evidently AI data/concept drift detection.

## Quickstart

```bash
cp .env.example .env
make up
make simulate
make serve
```

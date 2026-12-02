from datetime import datetime

# Airflow DAG definition placeholder for daily feature materialization & model retraining
DAG_CONFIG = {
    "dag_id": "mobile_money_fraud_daily_pipeline",
    "schedule_interval": "@daily",
    "start_date": datetime(2026, 1, 1),
    "catchup": False,
}

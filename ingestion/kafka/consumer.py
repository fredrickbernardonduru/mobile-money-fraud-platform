import json
import logging

logger = logging.getLogger(__name__)


def consume_transactions(bootstrap_servers: str, topic: str):
    logger.info("Connecting to Kafka at %s on topic %s", bootstrap_servers, topic)
    # Placeholder for confluent_kafka / kafka-python consumer loop

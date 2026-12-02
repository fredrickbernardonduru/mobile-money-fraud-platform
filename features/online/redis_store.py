class OnlineFeatureStore:
    def __init__(self, host: str = "localhost", port: int = 6379):
        self.host = host
        self.port = port

    def get_entity_features(self, entity_id: str) -> dict:
        # Placeholder for Redis HGETALL lookup
        return {
            "sender_tx_count_1h": 1,
            "sender_tx_amount_sum_1h": 1200.0,
            "sender_unique_receivers_24h": 1,
            "device_change_flag": 0,
            "amount_to_avg_ratio_30d": 1.0,
        }

FEATURE_DEFINITIONS = [
    {"name": "sender_tx_count_1h", "dtype": "int64", "window": "1h"},
    {"name": "sender_tx_amount_sum_1h", "dtype": "float64", "window": "1h"},
    {"name": "sender_unique_receivers_24h", "dtype": "int64", "window": "24h"},
    {"name": "device_change_flag", "dtype": "int64", "window": "realtime"},
    {"name": "amount_to_avg_ratio_30d", "dtype": "float64", "window": "30d"},
]

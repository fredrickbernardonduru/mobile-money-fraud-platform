def evaluate_hard_rules(tx: dict, features: dict) -> tuple[bool, list[str]]:
    triggered = []
    if tx.get("amount", 0) > 100000 and features.get("device_change_flag") == 1:
        triggered.append("RULE_HIGH_VALUE_NEW_DEVICE")
    if features.get("sender_tx_count_1h", 0) > 15:
        triggered.append("RULE_VELOCITY_BURST_1H")
    return (len(triggered) > 0), triggered

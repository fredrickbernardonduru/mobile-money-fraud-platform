def explain_prediction(features: dict) -> list[str]:
    reasons = []
    if features.get("device_change_flag") == 1:
        reasons.append("NEW_DEVICE_DETECTED")
    if features.get("amount_to_avg_ratio_30d", 1.0) > 5.0:
        reasons.append("ANOMALOUS_TRANSACTION_AMOUNT")
    return reasons

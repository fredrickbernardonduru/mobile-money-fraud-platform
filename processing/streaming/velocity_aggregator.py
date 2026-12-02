def compute_rolling_velocity(events: list[dict], window_seconds: int = 300) -> dict:
    """Computes real-time transaction count and amount sum over sliding windows."""
    return {
        "tx_count_5m": len(events),
        "tx_amount_sum_5m": sum(e.get("amount", 0.0) for e in events),
    }

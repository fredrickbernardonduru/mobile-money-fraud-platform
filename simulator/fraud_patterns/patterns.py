import random


def inject_sim_swap_ato(tx: dict) -> dict:
    """Simulates rapid drain after device/IMSI change."""
    tx["amount"] = round(random.uniform(45000.0, 150000.0), 2)
    tx["tx_type"] = "P2P"
    tx["channel"] = "APP"
    tx["device_id"] = f"NEW_DEV_{random.randint(10000, 99999)}"
    tx["is_fraud"] = 1
    tx["fraud_type"] = "SIM_SWAP_ATO"
    return tx


def inject_agent_collusion(tx: dict) -> dict:
    """Simulates rapid split cash-outs through colluding agents."""
    tx["amount"] = round(random.uniform(29000.0, 34999.0), 2)
    tx["tx_type"] = "CASH_OUT"
    tx["is_fraud"] = 1
    tx["fraud_type"] = "AGENT_COLLUSION"
    return tx

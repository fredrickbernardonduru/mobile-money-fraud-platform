import random
import uuid
from datetime import datetime, timezone


def generate_normal_transaction() -> dict:
    return {
        "transaction_id": str(uuid.uuid4()),
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "sender_id": f"USR_{random.randint(10000, 99999)}",
        "receiver_id": f"USR_{random.randint(10000, 99999)}",
        "agent_id": f"AGT_{random.randint(1000, 5000)}",
        "tx_type": random.choice(["P2P", "CASH_IN", "CASH_OUT", "MERCHANT_PAY"]),
        "amount": round(random.uniform(50.0, 15000.0), 2),
        "currency": "KES",
        "channel": random.choice(["USSD", "APP"]),
        "device_id": f"DEV_{random.randint(1000, 9999)}",
        "is_fraud": 0,
        "fraud_type": None,
    }

import json
from datetime import datetime, timezone


def route_to_dlq(raw_payload: str, error_reason: str) -> dict:
    return {
        "failed_at": datetime.now(timezone.utc).isoformat(),
        "error_reason": error_reason,
        "raw_payload": raw_payload,
    }

import random
from datetime import UTC, datetime


def generate_value(low, high) -> float:
    return round(random.uniform(low, high), 1)


def generate_telemetry(device_id) -> dict:
    return {
        "device_id": device_id,
        "temperature": generate_value(18, 28),
        "humidity": generate_value(30, 60),
        "timestamp": datetime.now(UTC).isoformat(),
    }
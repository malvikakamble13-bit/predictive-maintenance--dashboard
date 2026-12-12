"""Synthetic sensor readings for the academic demonstration."""
from datetime import datetime, timezone
import random

def generate_sensor_reading():
    """Return one simulated reading across five distinct sensor metrics."""
    # Occasionally introduce elevated readings to demonstrate dashboard alerts.
    stressed = random.random() < 0.16
    temperature = random.gauss(88 if stressed else 66, 5)
    vibration = random.gauss(6.0 if stressed else 2.1, 0.65)
    pressure = random.gauss(8.2 if stressed else 6.4, 0.55)
    rpm = random.gauss(1810 if stressed else 1500, 95)
    humidity = random.gauss(68 if stressed else 44, 7)

    return {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "temperature": round(max(20, min(120, temperature)), 2),
        "vibration": round(max(0, min(12, vibration)), 2),
        "pressure": round(max(0, min(15, pressure)), 2),
        "rpm": int(max(500, min(3000, rpm))),
        "humidity": round(max(5, min(100, humidity)), 2),
    }

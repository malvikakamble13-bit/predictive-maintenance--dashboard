"""FastAPI service and dashboard endpoints."""
import asyncio
import os
import logging

import httpx
from collections import deque
from contextlib import asynccontextmanager
from datetime import datetime, timezone
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.model import FEATURES, predict_failure_probability, train_model
from app.simulator import generate_sensor_reading

ALERT_THRESHOLD = 0.70
WEBHOOK_URL = os.getenv("WEBHOOK_URL")
logger = logging.getLogger(__name__)
history = deque(maxlen=60)
alerts = deque(maxlen=30)
latest = None
model = None
static_dir = Path(__file__).parent / "static"

def process_reading():
    """Generate, score, store and optionally alert on one sensor reading."""
    global latest
    reading = generate_sensor_reading()
    probability = predict_failure_probability(model, reading)
    risk = "HIGH" if probability >= ALERT_THRESHOLD else (
        "MEDIUM" if probability >= 0.40 else "LOW"
    )
    result = {
        "timestamp": reading["timestamp"],
        "sensors": {key: reading[key] for key in FEATURES},
        "failure_probability": round(probability, 4),
        "risk_level": risk,
        "alert": probability >= ALERT_THRESHOLD,
    }
    latest = result
    history.appendleft(result)

    if result["alert"]:
        # Avoid flooding the alert list: only record a new alert when the
        # immediately previous reading was not already in the high-risk state.
        previous_was_alert = len(history) > 1 and history[1]["alert"]
        if not previous_was_alert:
            alerts.appendleft({
                "timestamp": result["timestamp"],
                "failure_probability": result["failure_probability"],
                "message": "High predicted failure risk. Inspect equipment.",
                "status": "ACTIVE",
            })
    return result

async def send_webhook(alert_event):
    """Send an alert to an optional user-configured webhook endpoint."""
    if not WEBHOOK_URL:
        return
    try:
        async with httpx.AsyncClient(timeout=5.0) as client:
            response = await client.post(WEBHOOK_URL, json=alert_event)
            response.raise_for_status()
    except httpx.HTTPError as exc:
        logger.warning("Webhook delivery failed: %s", exc)

async def sensor_loop():
    while True:
        previous_alert_count = len(alerts)
        process_reading()
        if len(alerts) > previous_alert_count:
            await send_webhook(alerts[0])
        await asyncio.sleep(2)

@asynccontextmanager
async def lifespan(app: FastAPI):
    global model
    model = train_model()
    task = asyncio.create_task(sensor_loop())
    yield
    task.cancel()
    try:
        await task
    except asyncio.CancelledError:
        pass

app = FastAPI(
    title="Predictive Maintenance API",
    description="Academic demonstration of live sensor monitoring and failure-risk prediction.",
    version="1.0.0",
    lifespan=lifespan,
)
app.mount("/static", StaticFiles(directory=static_dir), name="static")

@app.get("/", include_in_schema=False)
def dashboard():
    return FileResponse(static_dir / "index.html")

@app.get("/api/health")
def health():
    return {"status": "healthy", "timestamp": datetime.now(timezone.utc).isoformat()}

@app.get("/api/live")
def live_data():
    if latest is None:
        return {"status": "warming_up", "message": "Waiting for first sensor reading."}
    return latest

@app.get("/api/history")
def sensor_history():
    return list(history)

@app.get("/api/alerts")
def alert_history():
    return list(alerts)

@app.get("/api/model-info")
def model_info():
    return {
        "model": "RandomForestClassifier",
        "prediction_window": "24 hours",
        "target": "binary: failure / no failure",
        "features": FEATURES,
        "alert_threshold": ALERT_THRESHOLD,
        "data_source": "synthetic demonstration data",
    }

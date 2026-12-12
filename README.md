# Predictive Maintenance Dashboard

An end-to-end academic demonstration of predictive maintenance for industrial equipment. The application simulates streaming sensor readings, estimates the probability of equipment failure within the next 24 hours using a Random Forest classifier, displays live metrics on a web dashboard, and creates alerts when the predicted risk crosses a configurable threshold.

> **Data and model note:** This project uses synthetic sensor data and a synthetic failure-labeling rule for demonstration. It is not validated for real industrial equipment and must not be used to make operational safety decisions.

## Features

- Simulated live sensor stream with five metrics: temperature, vibration, pressure, rotational speed (RPM), and humidity.
- Random Forest binary classifier (`failure within 24 hours` / `no failure within 24 hours`).
- Live dashboard with current readings, predicted failure probability, risk status, and recent alerts.
- Alert creation when predicted failure probability is at least **70%**.
- Alert history available through the API and dashboard.
- REST API built with FastAPI.
- Docker and Docker Compose deployment.
- Basic health and model-information endpoints.

## Architecture

```text
Synthetic Sensor Generator
          |
          v
   FastAPI Application <----> Random Forest Model
          |                           |
          v                           v
     REST API                 Failure probability
          |
          +------> Dashboard (HTML/CSS/JavaScript)
          |
          +------> Alert event history
```

## Project structure

```text
predictive-maintenance-dashboard/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── model.py
│   ├── simulator.py
│   └── static/
│       ├── index.html
│       ├── styles.css
│       └── dashboard.js
├── tests/
│   └── test_model.py
├── .dockerignore
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## Requirements

- Python 3.10 or newer, or Docker Desktop.
- Git (for uploading the project to GitHub).

## Run locally

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/predictive-maintenance-dashboard.git
cd predictive-maintenance-dashboard
```

### 2. Create and activate a virtual environment

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Start the application

```bash
uvicorn app.main:app --reload
```

Open **http://127.0.0.1:8000** in your browser.

Interactive API documentation is available at **http://127.0.0.1:8000/docs**.

## Run with Docker

Make sure Docker Desktop is running, then execute:

```bash
docker compose up --build
```

Optional webhook delivery can be enabled by adding `WEBHOOK_URL` to the `environment` section of `docker-compose.yml` before starting the container. Only use a webhook endpoint you own or are authorized to use.

Open **http://localhost:8000**.

To stop the application:

```bash
docker compose down
```

## API endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Dashboard interface |
| GET | `/api/health` | Application health |
| GET | `/api/live` | Latest sensor readings and prediction |
| GET | `/api/history` | Recent sensor readings |
| GET | `/api/alerts` | Recent alert events |
| GET | `/api/model-info` | Model type, features, and threshold |

Example response from `/api/live`:

```json
{
  "timestamp": "2026-01-01T12:00:00+00:00",
  "sensors": {
    "temperature": 72.4,
    "vibration": 3.1,
    "pressure": 6.2,
    "rpm": 1480,
    "humidity": 43.5
  },
  "failure_probability": 0.18,
  "risk_level": "LOW",
  "alert": false
}
```

Values are illustrative; live values change as the simulator runs.

## How the prediction works

1. The simulator generates five sensor measurements.
2. A synthetic historical dataset is generated to demonstrate model training.
3. A Random Forest classifier learns a binary target: whether the synthetic operating condition represents a possible failure within 24 hours.
4. Each new sensor reading is passed to the model.
5. The model returns a failure probability between 0 and 1.
6. When probability is greater than or equal to `0.70`, the application records an alert.

The target is a demonstration rule, not a verified physical failure model. A production implementation would require real, time-aligned equipment history, confirmed failure labels, validation across machines and time periods, monitoring for sensor drift, and an operationally approved alert policy.

## Alert behavior

The default threshold is `0.70` (70%). The API records an alert event when a new reading crosses the threshold. The dashboard shows the latest alert events. Alerts are recorded in application memory and can optionally be delivered to a webhook. Set the `WEBHOOK_URL` environment variable to a destination you control; the application sends a JSON POST when a new high-risk alert is recorded. No email or SMS provider is configured by default.

## Testing

Install dependencies, then run:

```bash
pytest
```

## Limitations and future improvements

- Replace synthetic data with real sensor streams or Apache Kafka.
- Persist readings and alerts in a database.
- Add authenticated users and role-based access.
- Integrate email, SMS, or webhook notifications.
- Add model evaluation, time-based validation, drift detection, and retraining.
- Configure equipment-specific thresholds with domain experts.

## License

This project is provided for educational and demonstration purposes. You may add a license file if your institution requires one.

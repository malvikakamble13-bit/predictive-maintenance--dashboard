# Predictive Maintenance Dashboard with Real-Time Alerts

An end-to-end Predictive Maintenance Dashboard that uses Machine Learning to monitor industrial equipment, predict potential failures, and generate real-time alerts based on sensor readings.

## Project Overview

Predictive maintenance helps identify possible equipment failures before they occur. This project demonstrates an intelligent monitoring system that collects simulated sensor data, processes it using a Machine Learning model, and displays equipment health information through an interactive web dashboard.

The system predicts the probability of equipment failure within the next 24 hours and generates an alert when the predicted failure probability reaches or exceeds 70%.

## Objectives

- Simulate real-time industrial sensor data.
- Monitor multiple equipment parameters.
- Apply Machine Learning for failure prediction.
- Display live sensor readings through an interactive dashboard.
- Generate automated alerts for high-risk conditions.
- Containerize the application using Docker.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend development |
| FastAPI | REST API development |
| Scikit-learn | Machine Learning |
| Random Forest | Failure prediction model |
| NumPy | Numerical operations |
| HTML | Dashboard structure |
| CSS | Dashboard styling |
| JavaScript | Interactive dashboard |
| Chart.js | Data visualization |
| Docker | Application containerization |

## System Features

### 1. Sensor Data Monitoring

The application simulates five different industrial sensor measurements:

- Temperature (°C)
- Vibration (mm/s)
- Pressure (bar)
- Rotational Speed (RPM)
- Humidity (%)

### 2. Machine Learning Prediction

A Random Forest Classifier is trained using synthetic historical sensor data.

The model performs binary classification:

- 0 – No predicted failure
- 1 – Predicted failure within 24 hours

It also calculates a failure probability for each new sensor reading.

### 3. Interactive Dashboard

The dashboard displays:

- Live sensor measurements
- Predicted failure probability
- Equipment risk status
- Failure probability trend
- Recent alerts
- Model information

### 4. Real-Time Alert System

The application monitors the predicted failure probability.

**Alert Threshold: 70%**

When the predicted failure probability reaches or exceeds 70%, the application generates a high-risk alert.

### 5. Docker Deployment

Docker is used to containerize the application and simplify deployment.

## Project Architecture

```text
Sensor Data Simulator
        |
        v
   FastAPI Backend
        |
        v
 Random Forest Model
        |
        v
 Failure Probability
        |
        v
   Alert Detection
        |
        v
 Interactive Dashboard
```

## Project Structure

```text
predictive-maintenance-dashboard/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── model.py
│   ├── simulator.py
│   │
│   └── static/
│       ├── index.html
│       ├── styles.css
│       └── dashboard.js
│
├── tests/
│   └── test_model.py
│
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── .dockerignore
├── .gitignore
└── README.md
```

## Installation and Setup

### Prerequisites

- Python 3.10 or above
- Visual Studio Code
- Git
- Docker Desktop (optional)

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/predictive-maintenance-dashboard.git
```

### Step 2: Navigate to the Project

```bash
cd predictive-maintenance-dashboard
```

### Step 3: Create a Virtual Environment

```bash
python3 -m venv .venv
```

Activate it on macOS/Linux:

```bash
source .venv/bin/activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Run the Application

```bash
uvicorn app.main:app --reload
```

### Step 6: Open the Dashboard

Open your browser and visit:

http://127.0.0.1:8000

API Documentation:

http://127.0.0.1:8000/docs

## Docker Deployment

To build and start the application using Docker:

```bash
docker compose up --build
```

Open:

http://localhost:8000

To stop the application:

```bash
docker compose down
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Dashboard |
| GET | `/api/health` | Application health |
| GET | `/api/live` | Latest sensor readings and prediction |
| GET | `/api/history` | Sensor reading history |
| GET | `/api/alerts` | Alert history |
| GET | `/api/model-info` | Machine Learning model information |

## Testing

Run the automated tests using:

```bash
pytest
```

The tests verify the training dataset structure and the model's probability prediction output.

## Expected Results

The completed application demonstrates:

- Continuous simulated sensor monitoring.
- Machine Learning-based failure probability prediction.
- Interactive visualization of sensor measurements.
- Automated high-risk alert generation.
- REST API integration.
- Docker-based deployment.

## Future Enhancements

- Apache Kafka integration for actual streaming sensor data.
- Database integration for historical records.
- Email and SMS notifications.
- Advanced Machine Learning models such as XGBoost.
- Equipment-specific prediction models.
- Sensor drift detection and model retraining.

## Limitations

This academic implementation uses simulated sensor readings and synthetically generated training labels. The prediction results demonstrate the workflow and are not validated against real industrial equipment failures. The current alert system records events within application memory rather than sending actual email or SMS notifications.

## Conclusion

The Predictive Maintenance Dashboard demonstrates how Machine Learning, sensor monitoring, real-time analytics, and automated alerts can work together to support proactive equipment maintenance.

The project provides an end-to-end academic implementation of a predictive maintenance system using Python, FastAPI, Scikit-learn, JavaScript, and Docker.

---

**Project:** Predictive Maintenance Dashboard with Real-Time Alerts  
**Category:** Machine Learning | Data Engineering | Predictive Analytics  
**Status:** Academic Project

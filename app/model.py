"""Synthetic training data and Random Forest failure-risk model."""
import numpy as np
from sklearn.ensemble import RandomForestClassifier

FEATURES = ["temperature", "vibration", "pressure", "rpm", "humidity"]

def build_training_data(samples=5000, random_state=42):
    """Create synthetic historical data and a binary 24-hour target.

    Labels are generated from an illustrative rule for demonstration only.
    They are not real equipment failure labels.
    """
    rng = np.random.default_rng(random_state)
    temperature = rng.normal(68, 13, samples).clip(25, 120)
    vibration = rng.normal(2.7, 1.5, samples).clip(0, 12)
    pressure = rng.normal(6.5, 1.1, samples).clip(1, 15)
    rpm = rng.normal(1500, 260, samples).clip(500, 3000)
    humidity = rng.normal(46, 17, samples).clip(5, 100)

    # Illustrative synthetic label rule: multiple abnormal signals increase risk.
    score = (
        (temperature > 84).astype(int)
        + (vibration > 4.8).astype(int)
        + (pressure > 8.0).astype(int)
        + (rpm > 1850).astype(int)
        + (humidity > 72).astype(int)
    )
    noisy_score = score + rng.normal(0, 0.45, samples)
    labels = (noisy_score >= 2.2).astype(int)

    features = np.column_stack(
        [temperature, vibration, pressure, rpm, humidity]
    )
    return features, labels

def train_model():
    """Train and return a reproducible Random Forest classifier."""
    x_train, y_train = build_training_data()
    model = RandomForestClassifier(
        n_estimators=140,
        max_depth=10,
        min_samples_leaf=3,
        class_weight="balanced",
        random_state=42,
    )
    model.fit(x_train, y_train)
    return model

def predict_failure_probability(model, reading):
    """Return estimated synthetic failure probability in the next 24 hours."""
    values = np.array([[reading[name] for name in FEATURES]], dtype=float)
    probabilities = model.predict_proba(values)[0]
    class_index = list(model.classes_).index(1)
    return float(probabilities[class_index])

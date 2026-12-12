from app.model import FEATURES, build_training_data, predict_failure_probability, train_model

def test_training_data_has_five_features_and_binary_labels():
    features, labels = build_training_data(samples=250)
    assert features.shape == (250, 5)
    assert set(labels).issubset({0, 1})
    assert len(FEATURES) == 5

def test_model_returns_probability_between_zero_and_one():
    model = train_model()
    reading = {
        "temperature": 70,
        "vibration": 2.5,
        "pressure": 6.5,
        "rpm": 1500,
        "humidity": 45,
    }
    probability = predict_failure_probability(model, reading)
    assert 0.0 <= probability <= 1.0

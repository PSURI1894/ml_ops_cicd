import numpy as np

from app.model import MODEL_PATH, load_model, predict_one, train_and_save_model


def test_training_creates_model_file():
    """Training pipeline should create a model artifact on disk."""
    # Ensure a fresh training run
    model = train_and_save_model()
    assert MODEL_PATH.exists()
    # Model should predict for a valid input
    preds = model.predict(np.zeros((1, 4)))
    assert preds.shape == (1,)


def test_load_model_returns_trained_model():
    model = load_model()
    preds = model.predict(np.ones((1, 4)))
    assert preds.shape == (1,)


def test_predict_one_returns_int_label():
    label = predict_one([5.1, 3.5, 1.4, 0.2])
    assert isinstance(label, int)
    # Iris dataset has 3 classes: 0, 1, 2
    assert 0 <= label <= 2

"""Simple entrypoint script to retrain and save the model.

This script is used in CI to validate that retraining works end-to-end.
"""
from .model import train_and_save_model


if __name__ == "__main__":
    model = train_and_save_model()
    print("Model retrained and saved.")

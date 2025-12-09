from pathlib import Path

import numpy as np
from joblib import dump, load
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

BASE_DIR = Path(__file__).resolve().parent.parent
ARTIFACTS_DIR = BASE_DIR / "artifacts"
MODEL_PATH = ARTIFACTS_DIR / "model.joblib"


def train_and_save_model():
    """Train a simple classifier on the Iris dataset and save it to disk."""
    ARTIFACTS_DIR.mkdir(parents=True, exist_ok=True)

    iris = load_iris()
    X_train, X_test, y_train, y_test = train_test_split(
        iris.data,
        iris.target,
        test_size=0.2,
        random_state=42,
        stratify=iris.target,
    )

    pipeline = Pipeline(
        steps=[
            ("scaler", StandardScaler()),
            ("clf", LogisticRegression(max_iter=200)),
        ]
    )
    pipeline.fit(X_train, y_train)

    dump(pipeline, MODEL_PATH)
    return pipeline


def load_model():
    """Load the trained model from disk, training it first if needed."""
    if not MODEL_PATH.exists():
        return train_and_save_model()
    return load(MODEL_PATH)


def predict_one(features):
    """Run a single prediction given a list-like of 4 numeric features."""
    model = load_model()
    arr = np.array(features, dtype=float).reshape(1, -1)
    pred = model.predict(arr)[0]
    return int(pred)

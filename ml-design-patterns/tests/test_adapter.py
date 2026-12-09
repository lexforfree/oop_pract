"""Tests for Adapter pattern."""

import numpy as np

from ml_patterns.structural.adapter import ExternalModel, ExternalModelAdapter


class FakeExternalModel(ExternalModel):
    """Test implementation of external model."""

    def __init__(self):
        self.trained = False

    def train_model(self, features: np.ndarray, labels: np.ndarray) -> None:
        self.trained = True

    def infer(self, features: np.ndarray) -> np.ndarray:
        return np.array([0] * len(features))


def test_adapter_adapts_fit():
    """Test that adapter adapts fit to train_model."""
    external = FakeExternalModel()
    adapter = ExternalModelAdapter(external)

    X = np.array([[1, 2], [3, 4]])
    y = np.array([0, 1])

    adapter.fit(X, y)
    assert external.trained is True


def test_adapter_adapts_predict():
    """Test that adapter adapts predict to infer."""
    external = FakeExternalModel()
    adapter = ExternalModelAdapter(external)

    X = np.array([[1, 2], [3, 4]])
    predictions = adapter.predict(X)

    assert len(predictions) == 2

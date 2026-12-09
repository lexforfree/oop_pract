"""Model training component."""

from typing import Protocol

import numpy as np


class Model(Protocol):
    """Model protocol."""

    def fit(self, X: np.ndarray, y: np.ndarray) -> None:
        """Train the model."""

    def predict(self, X: np.ndarray) -> np.ndarray:
        """Make predictions."""


class Trainer:
    """Handles model training."""

    def __init__(self, model: Model) -> None:
        self._model = model

    def train(self, X_train: np.ndarray, y_train: np.ndarray) -> Model:
        """Train the model."""
        self._model.fit(X_train, y_train)
        return self._model

    @property
    def model(self) -> Model:
        """Get the trained model."""
        return self._model

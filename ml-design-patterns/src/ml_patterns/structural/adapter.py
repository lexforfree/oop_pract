"""Adapter pattern for integrating external models."""

from typing import Protocol

import numpy as np


class Model(Protocol):
    """Standard model interface."""

    def fit(self, X: np.ndarray, y: np.ndarray) -> None:
        """Train the model."""

    def predict(self, X: np.ndarray) -> np.ndarray:
        """Make predictions."""


class ExternalModel:
    """External model with incompatible interface."""

    def train_model(self, features: np.ndarray, labels: np.ndarray) -> None:
        """Train with different method name."""
        raise NotImplementedError

    def infer(self, features: np.ndarray) -> np.ndarray:
        """Infer with different method name."""
        raise NotImplementedError


class ExternalModelAdapter:
    """Adapter to make ExternalModel compatible with Model interface."""

    def __init__(self, external_model: ExternalModel) -> None:
        self._external_model = external_model

    def fit(self, X: np.ndarray, y: np.ndarray) -> None:
        """Adapt fit to train_model."""
        self._external_model.train_model(X, y)

    def predict(self, X: np.ndarray) -> np.ndarray:
        """Adapt predict to infer."""
        return self._external_model.infer(X)

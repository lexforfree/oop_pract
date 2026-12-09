"""Factory Method pattern for model creation."""

from typing import Any, Protocol

import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier


class Model(Protocol):
    """Model protocol."""

    def fit(self, X: np.ndarray, y: np.ndarray) -> None:
        """Train the model."""

    def predict(self, X: np.ndarray) -> np.ndarray:
        """Make predictions."""


class ModelFactory:
    """Factory for creating ML models."""

    _models: dict[str, type[Model]] = {
        "logistic_regression": LogisticRegression,
        "decision_tree": DecisionTreeClassifier,
        "random_forest": RandomForestClassifier,
    }

    @classmethod
    def create(cls, model_type: str, **kwargs: Any) -> Model:
        """Create a model instance."""
        model_class = cls._models.get(model_type)
        if model_class is None:
            raise ValueError(
                f"Unknown model type: {model_type}. Available: {list(cls._models.keys())}"
            )
        return model_class(**kwargs)

    @classmethod
    def register_model(cls, name: str, model_class: type[Model]) -> None:
        """Register a new model type."""
        cls._models[name] = model_class

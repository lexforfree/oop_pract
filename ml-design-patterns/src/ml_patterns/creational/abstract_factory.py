"""Abstract Factory pattern for ML component families."""

from abc import ABC, abstractmethod
from typing import Protocol, cast

import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler


class Model(Protocol):
    """Model protocol."""

    def fit(self, X: np.ndarray, y: np.ndarray) -> None:
        """Train the model."""

    def predict(self, X: np.ndarray) -> np.ndarray:
        """Make predictions."""


class Preprocessor(Protocol):
    """Preprocessor protocol."""

    def fit_transform(self, X: np.ndarray) -> np.ndarray:
        """Fit and transform data."""

    def transform(self, X: np.ndarray) -> np.ndarray:
        """Transform data."""


class Evaluator(Protocol):
    """Evaluator protocol."""

    def evaluate(self, y_true: np.ndarray, y_pred: np.ndarray) -> float:
        """Calculate metric."""


class AbstractMLFactory(ABC):
    """Abstract factory for ML components."""

    @abstractmethod
    def create_model(self) -> Model:
        """Create a model."""

    @abstractmethod
    def create_preprocessor(self) -> Preprocessor:
        """Create a preprocessor."""

    @abstractmethod
    def create_evaluator(self) -> Evaluator:
        """Create an evaluator."""


class ClassicMLFactory(AbstractMLFactory):
    """Factory for classic ML components."""

    def create_model(self) -> Model:
        """Create a logistic regression model."""
        return cast(Model, LogisticRegression(random_state=42, max_iter=1000))

    def create_preprocessor(self) -> Preprocessor:
        """Create a standard scaler."""
        return cast(Preprocessor, StandardScaler())

    def create_evaluator(self) -> Evaluator:
        """Create an accuracy evaluator."""
        return AccuracyEvaluator()


class SimpleMLFactory(AbstractMLFactory):
    """Factory for simplified ML components."""

    def create_model(self) -> Model:
        """Create a simple logistic regression."""
        return cast(Model, LogisticRegression(random_state=42, max_iter=100))

    def create_preprocessor(self) -> Preprocessor:
        """Create a no-op preprocessor."""
        return NoOpPreprocessor()

    def create_evaluator(self) -> Evaluator:
        """Create a simple evaluator."""
        return AccuracyEvaluator()


class NoOpPreprocessor:
    """Preprocessor that does nothing."""

    def fit_transform(self, X: np.ndarray) -> np.ndarray:
        return X

    def transform(self, X: np.ndarray) -> np.ndarray:
        return X


class AccuracyEvaluator:
    """Simple accuracy evaluator."""

    def evaluate(self, y_true: np.ndarray, y_pred: np.ndarray) -> float:
        return float((y_true == y_pred).mean())

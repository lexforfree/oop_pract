"""Model evaluation component."""

from typing import Protocol

import numpy as np
from sklearn.metrics import accuracy_score, f1_score


class MetricStrategy(Protocol):
    """Metric strategy protocol."""

    def calculate(self, y_true: np.ndarray, y_pred: np.ndarray) -> float:
        """Calculate metric."""


class AccuracyMetric:
    """Accuracy metric."""

    def calculate(self, y_true: np.ndarray, y_pred: np.ndarray) -> float:
        return float(accuracy_score(y_true, y_pred))


class F1Metric:
    """F1 score metric."""

    def calculate(self, y_true: np.ndarray, y_pred: np.ndarray) -> float:
        return float(f1_score(y_true, y_pred, average="weighted"))


class Evaluator:
    """Evaluates model predictions."""

    def __init__(self, strategy: MetricStrategy) -> None:
        self._strategy = strategy

    def evaluate(self, y_true: np.ndarray, y_pred: np.ndarray) -> float:
        """Evaluate predictions."""
        return self._strategy.calculate(y_true, y_pred)

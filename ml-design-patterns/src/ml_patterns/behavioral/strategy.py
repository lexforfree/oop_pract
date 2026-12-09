"""Strategy pattern for metric evaluation."""

from typing import Protocol

import numpy as np
from sklearn.metrics import accuracy_score, balanced_accuracy_score, f1_score


class MetricStrategy(Protocol):
    """Strategy for calculating metrics."""

    def calculate(self, y_true: np.ndarray, y_pred: np.ndarray) -> float:
        """Calculate the metric."""


class AccuracyStrategy:
    """Accuracy metric strategy."""

    def calculate(self, y_true: np.ndarray, y_pred: np.ndarray) -> float:
        return float(accuracy_score(y_true, y_pred))


class F1Strategy:
    """F1 score metric strategy."""

    def calculate(self, y_true: np.ndarray, y_pred: np.ndarray) -> float:
        return float(f1_score(y_true, y_pred, average="weighted"))


class BalancedAccuracyStrategy:
    """Balanced accuracy metric strategy."""

    def calculate(self, y_true: np.ndarray, y_pred: np.ndarray) -> float:
        return float(balanced_accuracy_score(y_true, y_pred))


class Evaluator:
    """Evaluator that uses a strategy for metrics."""

    def __init__(self, strategy: MetricStrategy) -> None:
        self._strategy = strategy

    def evaluate(self, y_true: np.ndarray, y_pred: np.ndarray) -> float:
        """Evaluate using the current strategy."""
        return self._strategy.calculate(y_true, y_pred)

    def set_strategy(self, strategy: MetricStrategy) -> None:
        """Change the evaluation strategy."""
        self._strategy = strategy

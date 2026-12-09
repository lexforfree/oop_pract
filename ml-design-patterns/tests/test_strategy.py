"""Tests for Strategy pattern."""

import numpy as np

from ml_patterns.behavioral.strategy import (
    AccuracyStrategy,
    Evaluator,
    F1Strategy,
)


def test_accuracy_strategy():
    """Test accuracy metric calculation."""
    strategy = AccuracyStrategy()
    y_true = np.array([0, 1, 2, 0, 1])
    y_pred = np.array([0, 1, 1, 0, 1])
    score = strategy.calculate(y_true, y_pred)
    assert score == 0.8


def test_f1_strategy():
    """Test F1 metric calculation."""
    strategy = F1Strategy()
    y_true = np.array([0, 1, 2, 0, 1])
    y_pred = np.array([0, 1, 1, 0, 1])
    score = strategy.calculate(y_true, y_pred)
    assert 0 <= score <= 1


def test_evaluator_uses_strategy():
    """Test that evaluator uses the provided strategy."""
    evaluator = Evaluator(AccuracyStrategy())
    y_true = np.array([0, 1, 0])
    y_pred = np.array([0, 1, 0])
    score = evaluator.evaluate(y_true, y_pred)
    assert score == 1.0


def test_evaluator_changes_strategy():
    """Test that evaluator can change strategy."""
    evaluator = Evaluator(AccuracyStrategy())
    y_true = np.array([0, 1, 2, 0, 1])
    y_pred = np.array([0, 1, 1, 0, 1])

    score1 = evaluator.evaluate(y_true, y_pred)
    evaluator.set_strategy(F1Strategy())
    score2 = evaluator.evaluate(y_true, y_pred)

    # Scores may differ between strategies
    assert isinstance(score1, float)
    assert isinstance(score2, float)

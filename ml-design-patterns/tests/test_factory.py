"""Tests for Factory pattern."""

import pytest
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier

from ml_patterns.creational.factory import ModelFactory


def test_factory_creates_logistic_regression():
    """Test that factory creates logistic regression model."""
    model = ModelFactory.create("logistic_regression", random_state=42)
    assert isinstance(model, LogisticRegression)


def test_factory_creates_decision_tree():
    """Test that factory creates decision tree model."""
    model = ModelFactory.create("decision_tree", random_state=42)
    assert isinstance(model, DecisionTreeClassifier)


def test_factory_creates_random_forest():
    """Test that factory creates a random forest model advertised by ModelType."""
    model = ModelFactory.create("random_forest", random_state=42)
    assert isinstance(model, RandomForestClassifier)


def test_factory_raises_error_for_unknown_model():
    """Test that factory raises error for unknown model type."""
    with pytest.raises(ValueError, match="Unknown model type"):
        ModelFactory.create("unknown_model")


def test_factory_registers_new_model():
    """Test that factory can register new model types."""

    class DummyModel:
        def __init__(self, **kwargs):
            pass

    ModelFactory.register_model("dummy", DummyModel)
    model = ModelFactory.create("dummy")
    assert isinstance(model, DummyModel)

"""Tests for Builder pattern."""

import pytest

from ml_patterns.creational.builder import ExperimentConfigBuilder
from ml_patterns.domain.config import MetricType, ModelType


def test_builder_creates_valid_config():
    """Test that builder creates valid configuration."""
    config = (
        ExperimentConfigBuilder()
        .model("logistic_regression")
        .test_size(0.2)
        .metric("accuracy")
        .random_state(42)
        .build()
    )
    assert config.model_type == ModelType.LOGISTIC_REGRESSION
    assert config.test_size == 0.2
    assert config.metric == MetricType.ACCURACY
    assert config.random_state == 42


def test_builder_validates_test_size():
    """Test that builder validates test_size."""
    with pytest.raises(ValueError, match="test_size must be between 0 and 1"):
        ExperimentConfigBuilder().test_size(1.5).build()

    with pytest.raises(ValueError, match="test_size must be between 0 and 1"):
        ExperimentConfigBuilder().test_size(-0.1).build()


def test_builder_validates_random_state():
    """Test that builder validates random_state."""
    with pytest.raises(ValueError, match="random_state must be an integer"):
        ExperimentConfigBuilder().random_state("42").build()


def test_builder_fluent_interface():
    """Test that builder provides fluent interface."""
    builder = ExperimentConfigBuilder()
    config = builder.model("decision_tree").test_size(0.3).metric("f1").scale_features().build()
    assert config.scale_features is True

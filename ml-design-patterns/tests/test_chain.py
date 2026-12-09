"""Tests for Chain of Responsibility pattern."""

import numpy as np
import pandas as pd

from ml_patterns.behavioral.chain import (
    MissingValuesCheck,
    SchemaCheck,
    TargetCheck,
)


def test_schema_check_passes_dataframe():
    """Test that schema check passes for valid DataFrame."""
    handler = SchemaCheck()
    df = pd.DataFrame({"a": [1, 2, 3], "b": [4, 5, 6]})
    result = handler.handle(df)
    assert result.is_valid is True


def test_schema_check_fails_for_invalid_type():
    """Test that schema check fails for invalid type."""
    handler = SchemaCheck()
    result = handler.handle("not a dataframe")
    assert result.is_valid is False
    assert "must be DataFrame or ndarray" in result.error_message


def test_missing_values_check_detects_nans():
    """Test that missing values check detects NaN values."""
    handler = MissingValuesCheck()
    df = pd.DataFrame({"a": [1, np.nan, 3]})
    result = handler.handle(df)
    assert result.is_valid is False
    assert "missing values" in result.error_message


def test_chain_passes_valid_data():
    """Test that chain passes valid data through all handlers."""
    handler = SchemaCheck()
    handler.set_next(MissingValuesCheck())

    df = pd.DataFrame({"a": [1, 2, 3], "b": [4, 5, 6]})
    result = handler.handle(df)
    assert result.is_valid is True


def test_chain_stops_at_first_error():
    """Test that chain stops at first validation error."""
    handler = SchemaCheck()
    handler.set_next(MissingValuesCheck())

    result = handler.handle("invalid")
    assert result.is_valid is False
    assert "must be DataFrame or ndarray" in result.error_message


def test_target_check_validates_column():
    """Test that target check validates column existence."""
    handler = TargetCheck("target")
    df = pd.DataFrame({"a": [1, 2, 3]})
    result = handler.handle(df)
    assert result.is_valid is False
    assert "not found" in result.error_message

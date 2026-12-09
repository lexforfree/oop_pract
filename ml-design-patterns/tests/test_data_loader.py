"""Tests for dataset loading and splitting."""

import numpy as np
import pytest

from ml_patterns.pipeline.data_loader import DataLoader


@pytest.mark.parametrize("dataset_name", ["iris", "breast_cancer"])
def test_loader_returns_stratified_split(dataset_name: str) -> None:
    """Test that each class is represented in both reproducible splits."""
    first = DataLoader.load(dataset_name, test_size=0.25, random_state=0)
    second = DataLoader.load(dataset_name, test_size=0.25, random_state=0)

    assert first.target_name == "target"
    assert first.X_train.shape == second.X_train.shape
    np.testing.assert_array_equal(first.X_train, second.X_train)
    np.testing.assert_array_equal(first.y_train, second.y_train)
    assert set(first.y_train) == set(first.y_test)


def test_loader_rejects_unknown_dataset() -> None:
    """Test that unsupported dataset names produce a useful error."""
    with pytest.raises(ValueError, match="Unknown dataset"):
        DataLoader.load("unknown")

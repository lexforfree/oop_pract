"""Tests for Composite pattern."""

import numpy as np

from ml_patterns.structural.composite import (
    FeatureSelector,
    FillMissingValues,
    PreprocessingPipeline,
    StandardScalerStep,
)


def test_pipeline_adds_steps():
    """Test that pipeline can add steps."""
    pipeline = PreprocessingPipeline()
    pipeline.add_step(FillMissingValues())
    pipeline.add_step(StandardScalerStep())
    assert len(pipeline._steps) == 2


def test_pipeline_removes_steps():
    """Test that pipeline can remove steps."""
    pipeline = PreprocessingPipeline()
    pipeline.add_step(FillMissingValues())
    pipeline.add_step(StandardScalerStep())
    pipeline.remove_step(0)
    assert len(pipeline._steps) == 1


def test_pipeline_transforms_data():
    """Test that pipeline transforms data through all steps."""
    pipeline = PreprocessingPipeline()
    pipeline.add_step(FillMissingValues())
    pipeline.add_step(StandardScalerStep())

    X = np.array([[1.0, 2.0], [3.0, 4.0], [5.0, 6.0]])
    X_transformed = pipeline.fit_transform(X)

    assert X_transformed.shape == X.shape


def test_feature_selector():
    """Test that feature selector selects specific features."""
    pipeline = PreprocessingPipeline()
    pipeline.add_step(FeatureSelector(indices=[0]))

    X = np.array([[1.0, 2.0, 3.0], [4.0, 5.0, 6.0]])
    X_transformed = pipeline.fit_transform(X)

    assert X_transformed.shape == (2, 1)

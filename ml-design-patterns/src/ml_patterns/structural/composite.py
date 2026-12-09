"""Composite pattern for preprocessing pipeline."""

from typing import Protocol, cast

import numpy as np
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler


class PreprocessingStep(Protocol):
    """Step in preprocessing pipeline."""

    def transform(self, X: np.ndarray) -> np.ndarray:
        """Transform the data."""

    def fit_transform(self, X: np.ndarray) -> np.ndarray:
        """Fit and transform the data."""


class FillMissingValues:
    """Step to fill missing values."""

    def __init__(self, strategy: str = "mean") -> None:
        self._imputer = SimpleImputer(strategy=strategy)

    def fit_transform(self, X: np.ndarray) -> np.ndarray:
        return cast(np.ndarray, self._imputer.fit_transform(X))

    def transform(self, X: np.ndarray) -> np.ndarray:
        return cast(np.ndarray, self._imputer.transform(X))


class StandardScalerStep:
    """Step to standardize features."""

    def __init__(self) -> None:
        self._scaler = StandardScaler()

    def fit_transform(self, X: np.ndarray) -> np.ndarray:
        return cast(np.ndarray, self._scaler.fit_transform(X))

    def transform(self, X: np.ndarray) -> np.ndarray:
        return cast(np.ndarray, self._scaler.transform(X))


class FeatureSelector:
    """Step to select specific features."""

    def __init__(self, indices: list[int]) -> None:
        self._indices = indices

    def fit_transform(self, X: np.ndarray) -> np.ndarray:
        return X[:, self._indices]

    def transform(self, X: np.ndarray) -> np.ndarray:
        return X[:, self._indices]


class PreprocessingPipeline:
    """Composite preprocessing pipeline."""

    def __init__(self) -> None:
        self._steps: list[PreprocessingStep] = []

    def add_step(self, step: PreprocessingStep) -> "PreprocessingPipeline":
        """Add a preprocessing step."""
        self._steps.append(step)
        return self

    def remove_step(self, index: int) -> None:
        """Remove a preprocessing step."""
        if 0 <= index < len(self._steps):
            self._steps.pop(index)

    def fit_transform(self, X: np.ndarray) -> np.ndarray:
        """Apply all steps to data."""
        data = X.copy()
        for step in self._steps:
            data = step.fit_transform(data)
        return data

    def transform(self, X: np.ndarray) -> np.ndarray:
        """Transform data using fitted steps."""
        data = X.copy()
        for step in self._steps:
            data = step.transform(data)
        return data

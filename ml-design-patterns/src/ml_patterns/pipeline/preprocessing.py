"""Data preprocessing component."""

from typing import cast

import numpy as np
from sklearn.preprocessing import StandardScaler


class Preprocessor:
    """Handles data preprocessing."""

    def __init__(self, scale: bool = False) -> None:
        self._scale = scale
        self._scaler = StandardScaler() if scale else None

    def fit_transform(self, X_train: np.ndarray) -> np.ndarray:
        """Fit and transform training data."""
        if self._scale and self._scaler:
            return cast(np.ndarray, self._scaler.fit_transform(X_train))
        return X_train

    def transform(self, X: np.ndarray) -> np.ndarray:
        """Transform data."""
        if self._scale and self._scaler:
            return cast(np.ndarray, self._scaler.transform(X))
        return X

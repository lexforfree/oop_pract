"""Proxy pattern for lazy loading and caching."""

import pickle
from typing import Any, cast

import numpy as np


class LazyModelProxy:
    """Proxy that loads model only when needed."""

    def __init__(self, filepath: str) -> None:
        self._filepath = filepath
        self._model: Any = None
        self._loaded = False

    @property
    def is_loaded(self) -> bool:
        """Whether the wrapped model has been loaded."""
        return self._loaded

    def _load_model(self) -> Any:
        """Load model from file."""
        if not self._loaded:
            with open(self._filepath, "rb") as f:
                self._model = pickle.load(f)
            self._loaded = True
        return self._model

    def predict(self, X: np.ndarray) -> np.ndarray:
        """Predict with lazy loading."""
        model = self._load_model()
        return cast(np.ndarray, model.predict(X))

    def fit(self, X: np.ndarray, y: np.ndarray) -> None:
        """Fit the model."""
        model = self._load_model()
        model.fit(X, y)


class CachedModelProxy:
    """Proxy that caches predictions."""

    def __init__(self, model: Any) -> None:
        self._model = model
        self._cache: dict[tuple, np.ndarray] = {}

    def predict(self, X: np.ndarray) -> np.ndarray:
        """Predict with caching."""
        cache_key = tuple(X.flatten())
        if cache_key not in self._cache:
            self._cache[cache_key] = self._model.predict(X)
        return self._cache[cache_key]

    def clear_cache(self) -> None:
        """Clear the prediction cache."""
        self._cache.clear()

"""Prototype pattern for configuration copying."""

from copy import deepcopy
from dataclasses import replace
from typing import Any

from ml_patterns.domain.config import ExperimentConfig


class ConfigPrototype:
    """Prototype for experiment configurations."""

    def __init__(self, config: ExperimentConfig) -> None:
        self._config = config

    def clone(self, **changes: Any) -> ExperimentConfig:
        """Clone the configuration with optional changes."""
        return replace(self._config, **changes)

    def deep_clone(self) -> ExperimentConfig:
        """Deep clone the configuration."""
        return deepcopy(self._config)

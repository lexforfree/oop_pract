"""Facade pattern for simplified experiment execution."""

from __future__ import annotations

from datetime import UTC, datetime
from typing import Any

from ml_patterns.behavioral.observer import (
    ConsoleObserver,
    ExperimentEvent,
    Observer,
    Subject,
)
from ml_patterns.creational.builder import ExperimentConfigBuilder
from ml_patterns.infrastructure.file_storage import FileStorage
from ml_patterns.pipeline.runner import ExperimentRunner


class _FacadeEventForwarder(Observer):
    """Forward runner events to observers subscribed to the facade."""

    def __init__(self, facade: ExperimentFacade) -> None:
        self._facade = facade

    def update(self, event: ExperimentEvent) -> None:
        self._facade.notify(event)


class ExperimentFacade(Subject):
    """Facade for running ML experiments."""

    def __init__(self, storage_path: str = "artifacts") -> None:
        super().__init__()
        self._storage = FileStorage(storage_path)
        self._runner = ExperimentRunner()
        self._runner.subscribe(_FacadeEventForwarder(self))
        self.subscribe(ConsoleObserver())

    @classmethod
    def default(cls) -> ExperimentFacade:
        """Create facade with default settings."""
        return cls()

    def run(
        self,
        dataset_name: str = "iris",
        model_type: str = "logistic_regression",
        metric: str = "accuracy",
    ) -> dict[str, Any]:
        """Run a complete experiment with simplified interface."""
        # Create configuration
        config = (
            ExperimentConfigBuilder()
            .dataset(dataset_name)
            .model(model_type)
            .metric(metric)
            .experiment_id(
                f"{dataset_name}_{model_type}_{datetime.now(UTC).strftime('%Y%m%d_%H%M%S_%f')}"
            )
            .build()
        )

        # Run experiment using ExperimentRunner
        result = self._runner.run(config)

        # Save results
        self._storage.save_result(result)

        return result.to_dict()

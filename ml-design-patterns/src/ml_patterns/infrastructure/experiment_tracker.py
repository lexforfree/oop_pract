"""Experiment tracker for logging experiments."""

from datetime import UTC, datetime
from typing import Any


class ExperimentTracker:
    """Tracks experiment runs."""

    def __init__(self) -> None:
        self._experiments: dict[str, dict[str, Any]] = {}

    def log_start(self, experiment_id: str, config: dict[str, Any]) -> None:
        """Log experiment start."""
        self._experiments[experiment_id] = {
            "config": config,
            "start_time": datetime.now(UTC).isoformat(),
            "status": "running",
        }

    def log_end(
        self,
        experiment_id: str,
        status: str,
        metrics: dict[str, float] | None = None,
    ) -> None:
        """Log experiment end."""
        if experiment_id in self._experiments:
            self._experiments[experiment_id].update(
                {
                    "end_time": datetime.now(UTC).isoformat(),
                    "status": status,
                    "metrics": metrics or {},
                }
            )

    def get_experiment(self, experiment_id: str) -> dict[str, Any] | None:
        """Get experiment log."""
        return self._experiments.get(experiment_id)

    def list_experiments(self) -> list[str]:
        """List all experiment IDs."""
        return list(self._experiments.keys())

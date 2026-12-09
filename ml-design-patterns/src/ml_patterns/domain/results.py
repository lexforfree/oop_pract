"""Experiment results."""

from dataclasses import dataclass
from datetime import datetime
from typing import Any


@dataclass
class ExperimentResult:
    """Result of an ML experiment."""

    experiment_id: str
    dataset: str
    model: str
    metric: str
    score: float
    duration_seconds: float
    status: str
    timestamp: datetime
    additional_metrics: dict[str, float] | None = None

    def to_dict(self) -> dict[str, Any]:
        """Convert result to dictionary."""
        return {
            "experiment_id": self.experiment_id,
            "dataset": self.dataset,
            "model": self.model,
            "metric": self.metric,
            "score": self.score,
            "duration_seconds": self.duration_seconds,
            "status": self.status,
            "timestamp": self.timestamp.isoformat(),
            "additional_metrics": self.additional_metrics or {},
        }

"""Experiment domain model."""

from dataclasses import dataclass, field
from datetime import UTC, datetime
from enum import Enum
from typing import Any


class ExperimentStatus(str, Enum):
    """Status of an experiment."""

    CREATED = "created"
    VALIDATING = "validating"
    TRAINING = "training"
    EVALUATING = "evaluating"
    COMPLETED = "completed"
    FAILED = "failed"


@dataclass
class Experiment:
    """ML experiment."""

    experiment_id: str
    config: dict[str, Any]
    status: ExperimentStatus = ExperimentStatus.CREATED
    created_at: datetime = field(default_factory=lambda: datetime.now(UTC))
    updated_at: datetime = field(default_factory=lambda: datetime.now(UTC))
    error_message: str | None = None
    metrics: dict[str, float] = field(default_factory=dict)

    def transition_to(self, new_status: ExperimentStatus) -> None:
        """Transition to a new status with validation."""
        valid_transitions = {
            ExperimentStatus.CREATED: [
                ExperimentStatus.VALIDATING,
                ExperimentStatus.FAILED,
            ],
            ExperimentStatus.VALIDATING: [
                ExperimentStatus.TRAINING,
                ExperimentStatus.FAILED,
            ],
            ExperimentStatus.TRAINING: [
                ExperimentStatus.EVALUATING,
                ExperimentStatus.FAILED,
            ],
            ExperimentStatus.EVALUATING: [
                ExperimentStatus.COMPLETED,
                ExperimentStatus.FAILED,
            ],
            ExperimentStatus.COMPLETED: [],
            ExperimentStatus.FAILED: [],
        }

        if new_status not in valid_transitions[self.status]:
            raise ValueError(f"Invalid transition from {self.status} to {new_status}")

        self.status = new_status
        self.updated_at = datetime.now(UTC)

    def set_error(self, error_message: str) -> None:
        """Set error and transition to failed status."""
        self.error_message = error_message
        self.transition_to(ExperimentStatus.FAILED)

    def add_metric(self, name: str, value: float) -> None:
        """Add a metric result."""
        self.metrics[name] = value

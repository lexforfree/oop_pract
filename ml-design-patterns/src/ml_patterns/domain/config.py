"""Experiment configuration."""

from dataclasses import dataclass, field
from enum import Enum


class ModelType(str, Enum):
    """Supported model types."""

    LOGISTIC_REGRESSION = "logistic_regression"
    DECISION_TREE = "decision_tree"
    RANDOM_FOREST = "random_forest"


class MetricType(str, Enum):
    """Supported metric types."""

    ACCURACY = "accuracy"
    F1 = "f1"
    BALANCED_ACCURACY = "balanced_accuracy"


@dataclass(frozen=True)
class ExperimentConfig:
    """Configuration for ML experiment."""

    model_type: ModelType
    dataset_name: str = "iris"
    test_size: float = 0.2
    random_state: int | None = 42
    metric: MetricType = MetricType.ACCURACY
    scale_features: bool = False
    experiment_id: str = field(default_factory=lambda: "experiment_default")

    def __post_init__(self) -> None:
        """Validate configuration parameters."""
        if not 0 < self.test_size < 1:
            raise ValueError("test_size must be between 0 and 1")
        if self.random_state is not None and not isinstance(self.random_state, int):
            raise ValueError("random_state must be an integer or None")

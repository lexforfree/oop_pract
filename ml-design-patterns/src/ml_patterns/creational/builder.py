"""Builder pattern for experiment configuration."""

from ml_patterns.domain.config import ExperimentConfig, MetricType, ModelType


class ExperimentConfigBuilder:
    """Builder for ExperimentConfig."""

    def __init__(self) -> None:
        self._dataset_name = "iris"
        self._model_type: ModelType = ModelType.LOGISTIC_REGRESSION
        self._test_size: float = 0.2
        self._random_state: int | None = 42
        self._metric: MetricType = MetricType.ACCURACY
        self._scale_features: bool = False
        self._experiment_id: str = "experiment_default"

    def dataset(self, dataset_name: str) -> "ExperimentConfigBuilder":
        """Set the dataset name."""
        self._dataset_name = dataset_name
        return self

    def model(self, model_type: str | ModelType) -> "ExperimentConfigBuilder":
        """Set model type."""
        if isinstance(model_type, str):
            model_type = ModelType(model_type)
        self._model_type = model_type
        return self

    def test_size(self, size: float) -> "ExperimentConfigBuilder":
        """Set test size."""
        self._test_size = size
        return self

    def random_state(self, state: int | None) -> "ExperimentConfigBuilder":
        """Set random state."""
        self._random_state = state
        return self

    def metric(self, metric: str | MetricType) -> "ExperimentConfigBuilder":
        """Set metric type."""
        if isinstance(metric, str):
            metric = MetricType(metric)
        self._metric = metric
        return self

    def scale_features(self, scale: bool = True) -> "ExperimentConfigBuilder":
        """Enable or disable feature scaling."""
        self._scale_features = scale
        return self

    def experiment_id(self, exp_id: str) -> "ExperimentConfigBuilder":
        """Set experiment ID."""
        self._experiment_id = exp_id
        return self

    def build(self) -> ExperimentConfig:
        """Build the configuration with validation."""
        return ExperimentConfig(
            dataset_name=self._dataset_name,
            model_type=self._model_type,
            test_size=self._test_size,
            random_state=self._random_state,
            metric=self._metric,
            scale_features=self._scale_features,
            experiment_id=self._experiment_id,
        )

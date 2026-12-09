"""Experiment runner component."""

import time
from datetime import UTC, datetime
from typing import Any

from ml_patterns.behavioral.observer import EventType, ExperimentEvent, Subject
from ml_patterns.behavioral.state import ExperimentStateManager
from ml_patterns.behavioral.strategy import (
    AccuracyStrategy,
    BalancedAccuracyStrategy,
    Evaluator,
    F1Strategy,
    MetricStrategy,
)
from ml_patterns.domain.config import ExperimentConfig
from ml_patterns.domain.experiment import Experiment, ExperimentStatus
from ml_patterns.domain.results import ExperimentResult
from ml_patterns.pipeline.data_loader import DataLoader
from ml_patterns.pipeline.preprocessing import Preprocessor
from ml_patterns.pipeline.training import Trainer


class ExperimentRunner(Subject):
    """Runs ML experiments with observer pattern."""

    def __init__(self) -> None:
        super().__init__()
        self._experiment: Experiment | None = None

    def run(self, config: ExperimentConfig) -> ExperimentResult:
        """Run complete experiment."""
        self._experiment = Experiment(
            experiment_id=config.experiment_id,
            config=config.__dict__,
        )
        state = ExperimentStateManager.get_state(ExperimentStatus.CREATED)

        start_time = time.time()

        try:
            # Notify start
            self._notify(EventType.EXPERIMENT_STARTED, {"experiment_id": config.experiment_id})

            # Validation
            state.start_validation(self._experiment)
            self._notify(EventType.VALIDATION_FINISHED, {"status": "passed"})

            # Update state after validation
            state = ExperimentStateManager.get_state(self._experiment.status)

            # Load data
            dataset = DataLoader.load(
                dataset_name=config.dataset_name,
                test_size=config.test_size,
                random_state=(config.random_state if config.random_state is not None else 42),
            )

            # Preprocessing
            preprocessor = Preprocessor(scale=config.scale_features)
            X_train_processed = preprocessor.fit_transform(dataset.X_train)
            X_test_processed = preprocessor.transform(dataset.X_test)

            # Training
            state.start_training(self._experiment)
            self._notify(EventType.TRAINING_STARTED, {})

            from ml_patterns.creational.factory import ModelFactory

            model = ModelFactory.create(config.model_type.value, random_state=config.random_state)
            trainer = Trainer(model)
            trainer.train(X_train_processed, dataset.y_train)

            self._notify(EventType.TRAINING_FINISHED, {})

            # Update state after training
            state = ExperimentStateManager.get_state(self._experiment.status)

            # Evaluation
            state.start_evaluation(self._experiment)
            y_pred = model.predict(X_test_processed)

            metric_strategies: dict[str, MetricStrategy] = {
                "accuracy": AccuracyStrategy(),
                "f1": F1Strategy(),
                "balanced_accuracy": BalancedAccuracyStrategy(),
            }
            evaluator = Evaluator(metric_strategies[config.metric.value])
            score = evaluator.evaluate(dataset.y_test, y_pred)

            self._experiment.add_metric(config.metric.value, score)
            self._notify(EventType.EVALUATION_FINISHED, {config.metric.value: score})

            # Update state after evaluation
            state = ExperimentStateManager.get_state(self._experiment.status)

            # Complete
            state.complete(self._experiment)
            self._notify(EventType.EXPERIMENT_FINISHED, {})

            return ExperimentResult(
                experiment_id=config.experiment_id,
                dataset=config.dataset_name,
                model=config.model_type.value,
                metric=config.metric.value,
                score=score,
                duration_seconds=time.time() - start_time,
                status="completed",
                timestamp=datetime.now(UTC),
            )

        except Exception as e:
            state.fail(self._experiment, str(e))
            self._notify(EventType.EXPERIMENT_FAILED, {"error": str(e)})
            raise

    def _notify(self, event_type: EventType, data: dict[str, Any]) -> None:
        """Send notification to observers."""
        if self._experiment:
            event = ExperimentEvent(
                event_type=event_type,
                experiment_id=self._experiment.experiment_id,
                timestamp=datetime.now(UTC),
                data=data,
            )
            self.notify(event)

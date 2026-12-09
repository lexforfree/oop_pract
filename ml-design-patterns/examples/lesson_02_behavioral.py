"""Lesson 2: Behavioral Design Patterns.

Demonstrates Strategy, Observer, Chain of Responsibility, and State patterns
in the context of ML experiment execution.
"""

import numpy as np
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split

from ml_patterns.behavioral.chain import (
    MissingValuesCheck,
    SchemaCheck,
    TargetCheck,
)
from ml_patterns.behavioral.observer import (
    ConsoleObserver,
    EventType,
    ExperimentEvent,
    JsonMetricsObserver,
    SimpleTracker,
    Subject,
)
from ml_patterns.behavioral.state import (
    ExperimentStateManager,
    ExperimentStatus,
)
from ml_patterns.behavioral.strategy import (
    AccuracyStrategy,
    BalancedAccuracyStrategy,
    Evaluator,
    F1Strategy,
)
from ml_patterns.domain.experiment import Experiment


def main() -> None:
    print("=" * 60)
    print("Lesson 2: Behavioral Design Patterns")
    print("=" * 60)

    # Load sample data
    data = load_iris()
    X_train, X_test, y_train, y_test = train_test_split(
        data.data, data.target, test_size=0.2, random_state=42
    )

    # 1. Strategy Pattern
    print("\n1. Strategy Pattern - Metric Evaluation")
    print("-" * 40)

    y_pred = np.array([0, 1, 2, 0, 1, 2, 0, 1, 2, 0])
    y_true = np.array([0, 1, 2, 0, 1, 1, 0, 1, 2, 0])

    accuracy_evaluator = Evaluator(AccuracyStrategy())
    f1_evaluator = Evaluator(F1Strategy())
    balanced_evaluator = Evaluator(BalancedAccuracyStrategy())

    print(f"Accuracy: {accuracy_evaluator.evaluate(y_true, y_pred):.4f}")
    print(f"F1 Score: {f1_evaluator.evaluate(y_true, y_pred):.4f}")
    print(f"Balanced Accuracy: {balanced_evaluator.evaluate(y_true, y_pred):.4f}")

    # 2. Observer Pattern
    print("\n2. Observer Pattern - Event Notification")
    print("-" * 40)

    class TestSubject(Subject):
        def emit_event(self, event_type: EventType, data: dict) -> None:
            from datetime import UTC, datetime

            event = ExperimentEvent(
                event_type=event_type,
                experiment_id="test_exp",
                timestamp=datetime.now(UTC),
                data=data,
            )
            self.notify(event)

    subject = TestSubject()
    subject.subscribe(ConsoleObserver())
    subject.subscribe(JsonMetricsObserver("artifacts/test_metrics.json"))
    subject.subscribe(SimpleTracker())

    subject.emit_event(EventType.EXPERIMENT_STARTED, {"model": "logistic_regression"})
    subject.emit_event(EventType.TRAINING_FINISHED, {"epochs": 100})
    subject.emit_event(EventType.EVALUATION_FINISHED, {"accuracy": 0.95})

    # 3. Chain of Responsibility
    print("\n3. Chain of Responsibility - Data Validation")
    print("-" * 40)

    import pandas as pd

    # Valid data
    valid_df = pd.DataFrame(
        {
            "feature1": [1.0, 2.0, 3.0],
            "feature2": [4.0, 5.0, 6.0],
            "target": [0, 1, 0],
        }
    )

    # Invalid data (missing values)
    invalid_df = pd.DataFrame(
        {
            "feature1": [1.0, None, 3.0],
            "feature2": [4.0, 5.0, 6.0],
            "target": [0, 1, 0],
        }
    )

    validator = SchemaCheck()
    validator.set_next(MissingValuesCheck()).set_next(TargetCheck("target"))

    valid_result = validator.handle(valid_df)
    print(f"Valid data: {'PASS' if valid_result.is_valid else 'FAIL'}")

    invalid_result = validator.handle(invalid_df)
    print(f"Invalid data: {'PASS' if invalid_result.is_valid else 'FAIL'}")
    if not invalid_result.is_valid:
        print(f"  Error: {invalid_result.error_message}")

    # 4. State Pattern
    print("\n4. State Pattern - Experiment Lifecycle")
    print("-" * 40)

    experiment = Experiment(
        experiment_id="state_test",
        config={"model": "test"},
    )

    state = ExperimentStateManager.get_state(ExperimentStatus.CREATED)

    # Valid transitions
    state.start_validation(experiment)
    print(f"Status after start_validation: {experiment.status.value}")

    state = ExperimentStateManager.get_state(experiment.status)
    state.start_training(experiment)
    print(f"Status after start_training: {experiment.status.value}")

    state = ExperimentStateManager.get_state(experiment.status)
    state.start_evaluation(experiment)
    print(f"Status after start_evaluation: {experiment.status.value}")

    state = ExperimentStateManager.get_state(experiment.status)
    state.complete(experiment)
    print(f"Status after complete: {experiment.status.value}")

    # Invalid transition
    try:
        state.start_training(experiment)
    except ValueError as e:
        print(f"Invalid transition error: {e}")

    print("\n" + "=" * 60)
    print("Lesson 2 Complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()

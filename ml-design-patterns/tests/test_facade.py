"""Tests for Facade pattern."""

import numpy as np
from sklearn.metrics import f1_score

from ml_patterns.behavioral.observer import EventType, ExperimentEvent, Observer
from ml_patterns.creational.factory import ModelFactory
from ml_patterns.domain.dataset import Dataset
from ml_patterns.structural.facade import ExperimentFacade


class RecordingObserver(Observer):
    def __init__(self):
        self.events: list[ExperimentEvent] = []

    def update(self, event: ExperimentEvent) -> None:
        self.events.append(event)


def test_facade_creates_default():
    """Test that facade can be created with default settings."""
    facade = ExperimentFacade.default()
    assert facade is not None


def test_facade_run_returns_result():
    """Test that facade run returns a result dictionary."""
    facade = ExperimentFacade.default()
    result = facade.run(
        dataset_name="iris",
        model_type="logistic_regression",
        metric="accuracy",
    )
    assert isinstance(result, dict)
    assert "experiment_id" in result
    assert result["dataset"] == "iris"
    assert "model" in result
    assert "metric" in result
    assert "score" in result
    assert "status" in result


def test_facade_uses_selected_metric(monkeypatch, tmp_path):
    """Test that the configured metric strategy is used by the runner."""
    dataset = Dataset(
        X_train=np.array([[0.0], [1.0], [2.0], [3.0]]),
        X_test=np.array([[4.0], [5.0], [6.0], [7.0]]),
        y_train=np.array([0, 0, 1, 1]),
        y_test=np.array([0, 0, 0, 1]),
        feature_names=["feature"],
        target_name="label",
    )

    class FixedModel:
        def fit(self, X, y):
            pass

        def predict(self, X):
            return np.array([0, 0, 0, 0])

    monkeypatch.setattr(
        "ml_patterns.pipeline.data_loader.DataLoader.load",
        staticmethod(lambda **kwargs: dataset),
    )
    monkeypatch.setattr(ModelFactory, "create", lambda *args, **kwargs: FixedModel())

    result = ExperimentFacade(storage_path=str(tmp_path)).run(metric="f1")

    expected_score = f1_score(dataset.y_test, np.array([0, 0, 0, 0]), average="weighted")
    assert result["metric"] == "f1"
    assert result["score"] == expected_score


def test_facade_selects_requested_dataset(monkeypatch, tmp_path):
    """Test that the requested dataset reaches the loader and result."""
    requested: list[str] = []

    def load_dataset(dataset_name: str, **kwargs):
        requested.append(dataset_name)
        return Dataset(
            X_train=np.array([[0.0], [1.0], [2.0], [3.0]]),
            X_test=np.array([[4.0], [5.0]]),
            y_train=np.array([0, 0, 1, 1]),
            y_test=np.array([0, 1]),
            feature_names=["feature"],
            target_name="target",
        )

    monkeypatch.setattr(
        "ml_patterns.pipeline.data_loader.DataLoader.load",
        staticmethod(load_dataset),
    )
    result = ExperimentFacade(storage_path=str(tmp_path)).run(dataset_name="breast_cancer")

    assert requested == ["breast_cancer"]
    assert result["dataset"] == "breast_cancer"


def test_facade_forwards_runner_events(tmp_path):
    """Test that observers subscribed to the facade receive runner events."""
    facade = ExperimentFacade(storage_path=str(tmp_path))
    observer = RecordingObserver()
    facade.subscribe(observer)

    facade.run()

    event_types = [event.event_type for event in observer.events]
    assert EventType.EXPERIMENT_STARTED in event_types
    assert EventType.EXPERIMENT_FINISHED in event_types

"""Observer pattern for experiment event notification."""

import json
from abc import ABC, abstractmethod
from dataclasses import dataclass
from datetime import datetime
from enum import Enum
from typing import Any


class EventType(str, Enum):
    """Types of experiment events."""

    EXPERIMENT_STARTED = "experiment_started"
    VALIDATION_FINISHED = "validation_finished"
    TRAINING_STARTED = "training_started"
    TRAINING_FINISHED = "training_finished"
    EVALUATION_FINISHED = "evaluation_finished"
    EXPERIMENT_FINISHED = "experiment_finished"
    EXPERIMENT_FAILED = "experiment_failed"


@dataclass
class ExperimentEvent:
    """Event from an experiment."""

    event_type: EventType
    experiment_id: str
    timestamp: datetime
    data: dict[str, Any] | None = None


class Observer(ABC):
    """Observer interface for experiment events."""

    @abstractmethod
    def update(self, event: ExperimentEvent) -> None:
        """Handle an event."""


class Subject(ABC):
    """Subject that notifies observers."""

    def __init__(self) -> None:
        self._observers: list[Observer] = []

    def subscribe(self, observer: Observer) -> None:
        """Subscribe an observer."""
        self._observers.append(observer)

    def unsubscribe(self, observer: Observer) -> None:
        """Unsubscribe an observer."""
        if observer in self._observers:
            self._observers.remove(observer)

    def notify(self, event: ExperimentEvent) -> None:
        """Notify all observers."""
        for observer in self._observers:
            observer.update(event)


class ConsoleObserver(Observer):
    """Observer that logs events to console."""

    def update(self, event: ExperimentEvent) -> None:
        print(f"[{event.timestamp}] {event.event_type.value}: {event.experiment_id}")
        if event.data:
            for key, value in event.data.items():
                print(f"  {key}: {value}")


class JsonMetricsObserver(Observer):
    """Observer that saves metrics to JSON file."""

    def __init__(self, filepath: str) -> None:
        self._filepath = filepath
        self._metrics: dict[str, Any] = {}

    def update(self, event: ExperimentEvent) -> None:
        if event.event_type == EventType.EVALUATION_FINISHED and event.data:
            self._metrics.update(event.data)
            self._save()

    def _save(self) -> None:
        with open(self._filepath, "w") as f:
            json.dump(self._metrics, f, indent=2)


class SimpleTracker(Observer):
    """Simple experiment tracker."""

    def __init__(self) -> None:
        self._experiments: dict[str, dict[str, Any]] = {}

    def update(self, event: ExperimentEvent) -> None:
        exp_id = event.experiment_id
        if exp_id not in self._experiments:
            self._experiments[exp_id] = {"events": []}

        self._experiments[exp_id]["events"].append(
            {
                "type": event.event_type.value,
                "timestamp": event.timestamp.isoformat(),
                "data": event.data,
            }
        )

        if event.data:
            for key, value in event.data.items():
                self._experiments[exp_id][key] = value

    def get_experiment(self, exp_id: str) -> dict[str, Any] | None:
        """Get experiment data."""
        return self._experiments.get(exp_id)

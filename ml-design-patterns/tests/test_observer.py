"""Tests for Observer pattern."""

from datetime import UTC, datetime

from ml_patterns.behavioral.observer import (
    EventType,
    ExperimentEvent,
    Observer,
    Subject,
)


class MockObserver(Observer):
    """Mock observer for testing."""

    def __init__(self):
        self.events = []

    def update(self, event: ExperimentEvent) -> None:
        self.events.append(event)


def test_subject_notifies_observer():
    """Test that subject notifies observers."""
    subject = Subject()
    observer = MockObserver()
    subject.subscribe(observer)

    event = ExperimentEvent(
        event_type=EventType.EXPERIMENT_STARTED,
        experiment_id="test",
        timestamp=datetime.now(UTC),
        data={"key": "value"},
    )
    subject.notify(event)

    assert len(observer.events) == 1
    assert observer.events[0].event_type == EventType.EXPERIMENT_STARTED


def test_subject_notifies_multiple_observers():
    """Test that subject notifies all observers."""
    subject = Subject()
    observer1 = MockObserver()
    observer2 = MockObserver()
    subject.subscribe(observer1)
    subject.subscribe(observer2)

    event = ExperimentEvent(
        event_type=EventType.EXPERIMENT_STARTED,
        experiment_id="test",
        timestamp=datetime.now(UTC),
    )
    subject.notify(event)

    assert len(observer1.events) == 1
    assert len(observer2.events) == 1


def test_subject_unsubscribes_observer():
    """Test that subject can unsubscribe observers."""
    subject = Subject()
    observer = MockObserver()
    subject.subscribe(observer)
    subject.unsubscribe(observer)

    event = ExperimentEvent(
        event_type=EventType.EXPERIMENT_STARTED,
        experiment_id="test",
        timestamp=datetime.now(UTC),
    )
    subject.notify(event)

    assert len(observer.events) == 0

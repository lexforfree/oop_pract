"""Паттерны для потока данных и выполнения ML-эксперимента."""

from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Iterator
from dataclasses import dataclass
from typing import Protocol


Record = dict[str, object]

ROWS: list[Record] = [
    {"features": {"petal_length": 1.4}, "label": "setosa", "split": "train"},
    {"features": {"petal_length": 1.5}, "label": "setosa", "split": "train"},
    {"features": {"petal_length": 4.2}, "label": "versicolor", "split": "train"},
    {"features": {"petal_length": 4.5}, "label": "versicolor", "split": "test"},
]


class ValidationHandler:
    """Звено цепочки проверок одной записи."""

    def __init__(self) -> None:
        self._next: ValidationHandler | None = None

    def set_next(self, handler: ValidationHandler) -> ValidationHandler:
        self._next = handler
        return handler

    def handle(self, record: Record) -> str | None:
        """Проверить запись и передать ее следующему звену."""
        error = self._check(record)
        if error is not None:
            return error
        if self._next is not None:
            return self._next.handle(record)
        return None

    def _check(self, record: Record) -> str | None:
        raise NotImplementedError


class RequiredFields(ValidationHandler):
    def _check(self, record: Record) -> str | None:
        if not {"features", "label", "split"}.issubset(record):
            return "не хватает обязательного поля"
        return None


class NumericFeatures(ValidationHandler):
    def _check(self, record: Record) -> str | None:
        features = record.get("features")
        if not isinstance(features, dict) or not features:
            return "признаки должны быть непустым словарем"
        if any(not isinstance(value, (int, float)) for value in features.values()):
            return "значения признаков должны быть числовыми"
        return None


class KnownLabels(ValidationHandler):
    def _check(self, record: Record) -> str | None:
        if record.get("label") not in {"setosa", "versicolor"}:
            return "неизвестная метка класса"
        if record.get("split") not in {"train", "test"}:
            return "split должен быть train или test"
        return None


def build_validator() -> ValidationHandler:
    """Собрать цепочку, не связывая проверки друг с другом."""
    first = RequiredFields()
    first.set_next(NumericFeatures()).set_next(KnownLabels())
    return first


class Command(Protocol):
    """Команда с выполнением и возможностью отмены."""

    def execute(self) -> None:
        """Выполнить действие."""

    def undo(self) -> None:
        """Отменить действие."""


@dataclass
class ExperimentSettings:
    threshold: float = 2.5


class SetThresholdCommand:
    """Команда изменения порога с сохранением предыдущего значения."""

    def __init__(self, settings: ExperimentSettings, threshold: float) -> None:
        self._settings = settings
        self._threshold = threshold
        self._previous: float | None = None

    def execute(self) -> None:
        self._previous = self._settings.threshold
        self._settings.threshold = self._threshold

    def undo(self) -> None:
        if self._previous is not None:
            self._settings.threshold = self._previous


class CommandHistory:
    """Вызывает команды и хранит историю для отмены."""

    def __init__(self) -> None:
        self._history: list[Command] = []

    def run(self, command: Command) -> None:
        command.execute()
        self._history.append(command)

    def undo_last(self) -> None:
        if self._history:
            self._history.pop().undo()


class BatchIterator(Iterator[list[Record]]):
    """Выдает строки датасета порциями фиксированного размера."""

    def __init__(self, records: list[Record], batch_size: int) -> None:
        if batch_size <= 0:
            raise ValueError("Размер порции должен быть положительным")
        self._records = records
        self._batch_size = batch_size
        self._position = 0

    def __iter__(self) -> BatchIterator:
        return self

    def __next__(self) -> list[Record]:
        if self._position >= len(self._records):
            raise StopIteration
        end = self._position + self._batch_size
        batch = self._records[self._position:end]
        self._position = end
        return batch


class MetricStrategy(Protocol):
    """Общий интерфейс для взаимозаменяемых метрик классификации."""

    def score(self, actual: list[str], predicted: list[str]) -> float:
        """Посчитать метрику для истинных и предсказанных меток."""


class Accuracy:
    def score(self, actual: list[str], predicted: list[str]) -> float:
        if len(actual) != len(predicted) or not actual:
            raise ValueError("Списки должны быть непустыми и одинаковой длины")
        correct = sum(left == right for left, right in zip(actual, predicted))
        return correct / len(actual)


class MacroRecall:
    def score(self, actual: list[str], predicted: list[str]) -> float:
        if len(actual) != len(predicted) or not actual:
            raise ValueError("Списки должны быть непустыми и одинаковой длины")
        labels = set(actual)
        recalls = []
        for label in labels:
            positives = [index for index, value in enumerate(actual) if value == label]
            recalls.append(sum(predicted[index] == label for index in positives) / len(positives))
        return sum(recalls) / len(recalls)


class ExperimentTemplate(ABC):
    """Фиксирует порядок эксперимента, оставляя детали этапов подклассам."""

    def run(self, records: list[Record]) -> float:
        train = [row for row in records if row["split"] == "train"]
        test = [row for row in records if row["split"] == "test"]
        if not train or not test:
            raise ValueError("Нужны непустые части train и test")
        self._fit(train)
        actual = [str(row["label"]) for row in test]
        predicted = self._predict(test)
        return self._score(actual, predicted)

    @abstractmethod
    def _fit(self, train: list[Record]) -> None:
        """Настроить модель по обучающей части."""

    @abstractmethod
    def _predict(self, test: list[Record]) -> list[str]:
        """Предсказать метки тестовых записей."""

    def _score(self, actual: list[str], predicted: list[str]) -> float:
        return Accuracy().score(actual, predicted)


class MajorityBaseline(ExperimentTemplate):
    """Конкретный эксперимент с простым базовым предсказателем."""

    def __init__(self) -> None:
        self._label = ""

    def _fit(self, train: list[Record]) -> None:
        labels = [str(row["label"]) for row in train]
        self._label = max(set(labels), key=labels.count)

    def _predict(self, test: list[Record]) -> list[str]:
        return [self._label for _ in test]


def main() -> None:
    validator = build_validator()
    print("Цепочка проверок:", [validator.handle(row) for row in ROWS])

    settings = ExperimentSettings()
    history = CommandHistory()
    history.run(SetThresholdCommand(settings, 3.0))
    print(f"Command изменил порог: {settings.threshold}")
    history.undo_last()
    print(f"Command отменил изменение: {settings.threshold}")

    batches = BatchIterator(ROWS, batch_size=2)
    print(f"Iterator, размеры порций: {[len(batch) for batch in batches]}")

    actual = ["setosa", "setosa", "versicolor"]
    predicted = ["setosa", "versicolor", "versicolor"]
    print(f"Strategy Accuracy: {Accuracy().score(actual, predicted):.2f}")
    print(f"Strategy MacroRecall: {MacroRecall().score(actual, predicted):.2f}")

    baseline = MajorityBaseline()
    print(f"Template Method baseline accuracy: {baseline.run(ROWS):.2f}")


if __name__ == "__main__":
    main()
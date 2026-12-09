"""Паттерны координации и состояния для учебного ML-процесса."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


Record = dict[str, object]


class WorkflowMediator:
    """Координирует этапы без прямых связей между компонентами."""

    def __init__(self) -> None:
        self.validator = RowValidator()
        self.encoder = FeatureEncoder()
        self.trainer = BaselineTrainer()

    def run(self, rows: list[Record]) -> str:
        checked = self.validator.validate(rows)
        features = self.encoder.transform(checked)
        return self.trainer.fit(features)


class RowValidator:
    def validate(self, rows: list[Record]) -> list[Record]:
        for row in rows:
            if "label" not in row or "features" not in row:
                raise ValueError("В записи нужны label и features")
        return rows


class FeatureEncoder:
    def transform(self, rows: list[Record]) -> list[tuple[float, str]]:
        return [
            (float(row["features"]["petal_length"]), str(row["label"]))
            for row in rows
        ]


class BaselineTrainer:
    def fit(self, samples: list[tuple[float, str]]) -> str:
        return max((label for _, label in samples), key=lambda label: sum(
            current == label for _, current in samples
        ))


@dataclass(frozen=True)
class TrainingMemento:
    """Неизменяемый снимок восстанавливаемых данных обучения."""

    epoch: int
    weights: tuple[float, ...]


class ToyTrainer:
    """Учебный объект обучения с возможностью сохранить прогресс."""

    def __init__(self) -> None:
        self.epoch = 0
        self.weights = [0.0, 0.0]

    def train_one_epoch(self) -> None:
        self.epoch += 1
        self.weights = [weight + 0.1 for weight in self.weights]

    def save(self) -> TrainingMemento:
        return TrainingMemento(self.epoch, tuple(self.weights))

    def restore(self, snapshot: TrainingMemento) -> None:
        self.epoch = snapshot.epoch
        self.weights = list(snapshot.weights)


class MetricObserver(Protocol):
    """Получатель обновлений метрик эксперимента."""

    def update(self, metrics: dict[str, float]) -> None:
        """Обработать очередное измерение метрик."""


class MetricPublisher:
    """Хранит подписчиков и оповещает их о новой метрике."""

    def __init__(self) -> None:
        self._observers: list[MetricObserver] = []

    def subscribe(self, observer: MetricObserver) -> None:
        self._observers.append(observer)

    def publish(self, metrics: dict[str, float]) -> None:
        for observer in self._observers:
            observer.update(metrics)


class ConsoleReporter:
    def update(self, metrics: dict[str, float]) -> None:
        print(f"Observer отчет: loss={metrics['loss']:.2f}")


class StopOnLoss:
    def __init__(self, target: float) -> None:
        self.target = target
        self.should_stop = False

    def update(self, metrics: dict[str, float]) -> None:
        self.should_stop = metrics["loss"] <= self.target


class ExperimentState(Protocol):
    """Состояние определяет допустимые действия эксперимента."""

    name: str

    def start(self, experiment: TrainingExperiment) -> None:
        """Запустить эксперимент из текущего состояния."""

    def finish(self, experiment: TrainingExperiment) -> None:
        """Завершить эксперимент из текущего состояния."""


class CreatedState:
    name = "created"

    def start(self, experiment: TrainingExperiment) -> None:
        experiment.state = RunningState()

    def finish(self, experiment: TrainingExperiment) -> None:
        raise RuntimeError("Нельзя завершить эксперимент до запуска")


class RunningState:
    name = "running"

    def start(self, experiment: TrainingExperiment) -> None:
        raise RuntimeError("Эксперимент уже запущен")

    def finish(self, experiment: TrainingExperiment) -> None:
        experiment.state = FinishedState()


class FinishedState:
    name = "finished"

    def start(self, experiment: TrainingExperiment) -> None:
        raise RuntimeError("Завершенный эксперимент нельзя запустить повторно")

    def finish(self, experiment: TrainingExperiment) -> None:
        raise RuntimeError("Эксперимент уже завершен")


class TrainingExperiment:
    def __init__(self) -> None:
        self.state: ExperimentState = CreatedState()

    def start(self) -> None:
        self.state.start(self)

    def finish(self) -> None:
        self.state.finish(self)


class Expression(Protocol):
    """Узел простого языка фильтрации записей."""

    def interpret(self, row: Record) -> bool:
        """Вычислить логическое выражение для строки."""


class FeatureGreaterThan:
    def __init__(self, feature: str, threshold: float) -> None:
        self.feature = feature
        self.threshold = threshold

    def interpret(self, row: Record) -> bool:
        features = row["features"]
        return float(features[self.feature]) > self.threshold


class LabelIs:
    def __init__(self, label: str) -> None:
        self.label = label

    def interpret(self, row: Record) -> bool:
        return row["label"] == self.label


class AndExpression:
    def __init__(self, left: Expression, right: Expression) -> None:
        self.left = left
        self.right = right

    def interpret(self, row: Record) -> bool:
        return self.left.interpret(row) and self.right.interpret(row)


class OrExpression:
    def __init__(self, left: Expression, right: Expression) -> None:
        self.left = left
        self.right = right

    def interpret(self, row: Record) -> bool:
        return self.left.interpret(row) or self.right.interpret(row)


class PipelineVisitor(Protocol):
    """Операции анализа над узлами учебного pipeline."""

    def visit_feature_step(self, step: FeatureStep) -> str:
        """Посетить этап выбора признака."""

    def visit_classifier_step(self, step: ClassifierStep) -> str:
        """Посетить этап классификации."""


class PipelineStep:
    def accept(self, visitor: PipelineVisitor) -> str:
        raise NotImplementedError


@dataclass
class FeatureStep(PipelineStep):
    feature: str

    def accept(self, visitor: PipelineVisitor) -> str:
        return visitor.visit_feature_step(self)


@dataclass
class ClassifierStep(PipelineStep):
    model_name: str

    def accept(self, visitor: PipelineVisitor) -> str:
        return visitor.visit_classifier_step(self)


class PipelineDescriptionVisitor:
    def visit_feature_step(self, step: FeatureStep) -> str:
        return f"признак={step.feature}"

    def visit_classifier_step(self, step: ClassifierStep) -> str:
        return f"модель={step.model_name}"


def main() -> None:
    rows: list[Record] = [
        {"features": {"petal_length": 1.4}, "label": "setosa"},
        {"features": {"petal_length": 4.2}, "label": "versicolor"},
    ]

    mediator = WorkflowMediator()
    print(f"Mediator выбрал базовый класс: {mediator.run(rows)}")

    trainer = ToyTrainer()
    trainer.train_one_epoch()
    snapshot = trainer.save()
    trainer.train_one_epoch()
    trainer.restore(snapshot)
    print(f"Memento восстановил эпоху {trainer.epoch}, веса {trainer.weights}")

    publisher = MetricPublisher()
    reporter = ConsoleReporter()
    early_stopper = StopOnLoss(target=0.2)
    publisher.subscribe(reporter)
    publisher.subscribe(early_stopper)
    publisher.publish({"loss": 0.15})
    print(f"Observer запросил остановку: {early_stopper.should_stop}")

    experiment = TrainingExperiment()
    experiment.start()
    print(f"State после старта: {experiment.state.name}")
    experiment.finish()
    print(f"State после завершения: {experiment.state.name}")

    filter_expression = AndExpression(
        FeatureGreaterThan("petal_length", 2.0),
        OrExpression(LabelIs("setosa"), LabelIs("versicolor")),
    )
    selected = [row for row in rows if filter_expression.interpret(row)]
    print(f"Interpreter выбрал строк: {len(selected)}")

    visitor = PipelineDescriptionVisitor()
    steps: list[PipelineStep] = [
        FeatureStep("petal_length"),
        ClassifierStep("majority_baseline"),
    ]
    print(f"Visitor: {[step.accept(visitor) for step in steps]}")


if __name__ == "__main__":
    main()
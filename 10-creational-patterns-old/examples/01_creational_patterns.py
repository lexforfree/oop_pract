"""Пять порождающих паттернов на примерах сборки ML-эксперимента."""

from __future__ import annotations

from abc import ABC, abstractmethod
from copy import deepcopy
from dataclasses import dataclass
from typing import ClassVar, Protocol


class ExperimentSettings:
    """Учебная реализация Singleton для демонстрации общей настройки."""

    _instance: ClassVar[ExperimentSettings | None] = None
    _initialized: ClassVar[bool] = False

    def __new__(cls) -> ExperimentSettings:
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self) -> None:
        if not type(self)._initialized:
            self.random_seed = 7
            type(self)._initialized = True


class Predictor(Protocol):
    """Минимальный контракт учебного классификатора."""

    def fit(self, rows: list[dict[str, object]]) -> Predictor:
        """Настроить модель по обучающим записям."""

    def predict(self, rows: list[dict[str, object]]) -> list[str]:
        """Вернуть метку для каждой записи."""


class MajorityPredictor:
    """Всегда предсказывает самый частый класс в обучающих данных."""

    def __init__(self) -> None:
        self._majority = "unknown"

    def fit(self, rows: list[dict[str, object]]) -> MajorityPredictor:
        labels = [str(row["label"]) for row in rows]
        self._majority = max(set(labels), key=labels.count)
        return self

    def predict(self, rows: list[dict[str, object]]) -> list[str]:
        return [self._majority for _ in rows]


class PetalRulePredictor:
    """Классификатор по одному числовому признаку, только для демонстрации."""

    def __init__(self, threshold: float = 2.5) -> None:
        self.threshold = threshold

    def fit(self, rows: list[dict[str, object]]) -> PetalRulePredictor:
        return self

    def predict(self, rows: list[dict[str, object]]) -> list[str]:
        return [
            "setosa" if float(row["petal_length"]) <= self.threshold else "other"
            for row in rows
        ]


class ExperimentCreator(ABC):
    """Общий алгоритм эксперимента с изменяемым фабричным методом."""

    @abstractmethod
    def create_predictor(self) -> Predictor:
        """Создать конкретный классификатор."""

    def run(self, rows: list[dict[str, object]]) -> list[str]:
        predictor = self.create_predictor()
        predictor.fit(rows)
        return predictor.predict(rows)


class MajorityExperiment(ExperimentCreator):
    def create_predictor(self) -> Predictor:
        return MajorityPredictor()


class PetalRuleExperiment(ExperimentCreator):
    def create_predictor(self) -> Predictor:
        return PetalRulePredictor(threshold=2.5)


class FeatureEncoder(Protocol):
    """Преобразователь записи в одно число для учебного классификатора."""

    def encode(self, row: dict[str, object]) -> float:
        """Извлечь числовое значение признака."""


class BinaryClassifier(Protocol):
    """Классификатор двух условных категорий."""

    def classify(self, value: float) -> str:
        """Вернуть категорию по преобразованному значению."""


class PetalLengthEncoder:
    def encode(self, row: dict[str, object]) -> float:
        return float(row["petal_length"])


class SepalLengthEncoder:
    def encode(self, row: dict[str, object]) -> float:
        return float(row["sepal_length"])


class ThresholdClassifier:
    def __init__(self, threshold: float, lower_label: str) -> None:
        self.threshold = threshold
        self.lower_label = lower_label

    def classify(self, value: float) -> str:
        return self.lower_label if value <= self.threshold else "other"


class ComponentFactory(Protocol):
    """Создает согласованную пару преобразователь-классификатор."""

    def create_encoder(self) -> FeatureEncoder:
        """Создать преобразователь признака."""

    def create_classifier(self) -> BinaryClassifier:
        """Создать классификатор для этого признака."""


class PetalFactory:
    def create_encoder(self) -> FeatureEncoder:
        return PetalLengthEncoder()

    def create_classifier(self) -> BinaryClassifier:
        return ThresholdClassifier(threshold=2.5, lower_label="setosa")


class SepalFactory:
    def create_encoder(self) -> FeatureEncoder:
        return SepalLengthEncoder()

    def create_classifier(self) -> BinaryClassifier:
        return ThresholdClassifier(threshold=5.5, lower_label="small_sepal")


def run_component_family(
    factory: ComponentFactory,
    rows: list[dict[str, object]],
) -> list[str]:
    """Использовать продукты семейства, не зная их конкретных классов."""
    encoder = factory.create_encoder()
    classifier = factory.create_classifier()
    return [classifier.classify(encoder.encode(row)) for row in rows]


@dataclass(frozen=True)
class ExperimentPlan:
    """Проверенная конфигурация учебного эксперимента."""

    name: str
    feature: str
    threshold: float
    split: str


class ExperimentBuilder:
    """Пошагово создает корректный план эксперимента."""

    def __init__(self) -> None:
        self._name = "baseline"
        self._feature = "petal_length"
        self._threshold = 2.5
        self._split = "train"

    def named(self, name: str) -> ExperimentBuilder:
        self._name = name
        return self

    def using_feature(self, feature: str) -> ExperimentBuilder:
        self._feature = feature
        return self

    def with_threshold(self, threshold: float) -> ExperimentBuilder:
        self._threshold = threshold
        return self

    def for_split(self, split: str) -> ExperimentBuilder:
        self._split = split
        return self

    def build(self) -> ExperimentPlan:
        if not self._name.strip():
            raise ValueError("Имя эксперимента не должно быть пустым")
        if self._feature not in {"petal_length", "sepal_length"}:
            raise ValueError("Неизвестный признак")
        if self._threshold <= 0:
            raise ValueError("Порог должен быть положительным")
        if self._split not in {"train", "test"}:
            raise ValueError("Выборка должна быть train или test")
        return ExperimentPlan(
            name=self._name,
            feature=self._feature,
            threshold=self._threshold,
            split=self._split,
        )


@dataclass
class ModelConfig:
    """Настройки модели с вложенным словарем параметров."""

    feature: str
    options: dict[str, float]


def main() -> None:
    rows: list[dict[str, object]] = [
        {"petal_length": 1.4, "sepal_length": 5.1, "label": "setosa"},
        {"petal_length": 4.2, "sepal_length": 6.0, "label": "versicolor"},
    ]

    first_settings = ExperimentSettings()
    second_settings = ExperimentSettings()
    print(f"Singleton: один объект = {first_settings is second_settings}")
    print(f"Общая настройка seed = {second_settings.random_seed}")

    for creator in [MajorityExperiment(), PetalRuleExperiment()]:
        print(f"Factory Method {type(creator).__name__}: {creator.run(rows)}")

    for factory in [PetalFactory(), SepalFactory()]:
        print(f"Abstract Factory {type(factory).__name__}: {run_component_family(factory, rows)}")

    plan = (
        ExperimentBuilder()
        .named("petal-baseline")
        .using_feature("petal_length")
        .with_threshold(2.5)
        .for_split("train")
        .build()
    )
    print(f"Builder: {plan}")

    prototype = ModelConfig(
        feature="petal_length",
        options={"threshold": 2.5, "weight": 1.0},
    )
    variant = deepcopy(prototype)
    variant.options["threshold"] = 3.0
    print(f"Prototype, шаблон: {prototype.options}")
    print(f"Prototype, вариант: {variant.options}")


if __name__ == "__main__":
    main()
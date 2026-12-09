"""Инкапсуляция, ABC, наследование и полиморфная оценка."""

from abc import ABC, abstractmethod


class Predictor(ABC):
    """Общий контракт простого предсказателя."""

    def __init__(self, name: str) -> None:
        self.__name = name

    @property
    def name(self) -> str:
        return self.__name

    @classmethod
    def from_config(cls, config: dict[str, str]) -> "Predictor":
        """Создать конкретный класс из минимальной конфигурации."""
        return cls(config.get("name", "unnamed"))

    @abstractmethod
    def predict(self, value: float) -> str:
        """Вернуть метку для одного числового значения."""


class ThresholdPredictor(Predictor):
    """Предсказывать класс по порогу одного признака."""

    __slots__ = ("threshold",)

    def __init__(self, name: str, threshold: float) -> None:
        super().__init__(name)
        self.threshold = threshold

    @classmethod
    def from_config(cls, config: dict[str, str]) -> "ThresholdPredictor":
        return cls(
            config.get("name", "threshold"),
            float(config.get("threshold", "3.0")),
        )

    def predict(self, value: float) -> str:
        return "large" if value >= self.threshold else "small"


class ConstantPredictor(Predictor):
    """Всегда возвращать заданную метку как базовую линию."""

    __slots__ = ("label",)

    def __init__(self, name: str, label: str) -> None:
        super().__init__(name)
        self.label = label

    def predict(self, value: float) -> str:
        return self.label


def evaluate(predictor: Predictor, values: list[float]) -> list[str]:
    """Обработать значения без знания конкретного класса предсказателя."""
    return [predictor.predict(value) for value in values]


def main() -> None:
    threshold_model = ThresholdPredictor.from_config({"name": "порог", "threshold": "3.0"})
    baseline = ConstantPredictor("базовый", "small")
    values = [1.4, 4.2, 2.8]

    for model in [threshold_model, baseline]:
        print(f"{model.name}: {evaluate(model, values)}")
    print(f"Наследование: {issubclass(ThresholdPredictor, Predictor)}")
    print(f"Принадлежность: {isinstance(threshold_model, Predictor)}")
    print(f"Name mangling: {threshold_model._Predictor__name}")


if __name__ == "__main__":
    main()
"""Аннотации для простого конвейера аудита классификационных данных."""

from collections.abc import Callable, Iterable, Mapping, Sequence
from dataclasses import dataclass
from typing import Any, Self, TypeAlias, TypeVar

FeatureName: TypeAlias = str
FeatureRow: TypeAlias = Mapping[FeatureName, float]
Metric: TypeAlias = Callable[[Sequence[str], Sequence[str]], float]
T = TypeVar("T")


@dataclass
class Observation:
    """Одна запись с числовыми признаками и меткой."""

    features: dict[FeatureName, float]
    label: str

    def with_label(self, label: str) -> Self:
        """Вернуть новую запись того же конкретного типа."""
        return type(self)(dict(self.features), label)


def mean_feature(rows: Iterable[FeatureRow], feature: FeatureName) -> float:
    """Вычислить среднее признака, принимая любой итерируемый источник."""
    total = 0.0
    count = 0
    for row in rows:
        total += row[feature]
        count += 1
    if count == 0:
        raise ValueError("Нельзя вычислить среднее пустой последовательности")
    return total / count


def identity(value: T) -> T:
    """Вернуть значение, сохранив его конкретный тип для анализатора."""
    return value


def accuracy(expected: Sequence[str], predicted: Sequence[str]) -> float:
    """Посчитать долю совпавших меток в учебном примере."""
    if len(expected) != len(predicted):
        raise ValueError("Количество ожидаемых и предсказанных меток различается")
    if not expected:
        raise ValueError("Нельзя считать точность на пустой выборке")
    correct = sum(left == right for left, right in zip(expected, predicted))
    return correct / len(expected)


def evaluate(metric: Metric, expected: Sequence[str], predicted: Sequence[str]) -> float:
    """Принять функцию метрики как значение."""
    return metric(expected, predicted)


def demonstrate_any(value: Any) -> Any:
    """Показать Any как временную границу нетипизированного API."""
    return value


def main() -> None:
    observations = [
        Observation({"petal_length": 1.4}, "setosa"),
        Observation({"petal_length": 1.6}, "setosa"),
        Observation({"petal_length": 4.2}, "versicolor"),
    ]
    average = mean_feature(
        (observation.features for observation in observations),
        "petal_length",
    )
    print(f"Среднее значение признака: {average:.2f}")
    print(f"Предсказанные метки: {identity([row.label for row in observations])}")
    print(f"Учебная accuracy: {evaluate(accuracy, ['A', 'B'], ['A', 'A']):.2f}")
    print(f"Новая запись: {observations[0].with_label('unknown')}")
    print(f"Any без автоматической проверки: {demonstrate_any('текст')}")


if __name__ == "__main__":
    main()
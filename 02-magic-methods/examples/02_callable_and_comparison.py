"""Арифметика, сравнение и вызываемый объект на примерах признаков."""


class FeatureVector:
    """Двухмерный вектор для простого примера признаков."""

    def __init__(self, first: float, second: float) -> None:
        self.values = (first, second)

    def __add__(self, other: object):
        if not isinstance(other, FeatureVector):
            return NotImplemented
        return FeatureVector(
            self.values[0] + other.values[0],
            self.values[1] + other.values[1],
        )

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, FeatureVector):
            return NotImplemented
        return self.values == other.values

    def __repr__(self) -> str:
        return f"FeatureVector(values={self.values!r})"


class ThresholdClassifier:
    """Игрушечный вызываемый классификатор по одному признаку."""

    def __init__(self, threshold: float) -> None:
        self.threshold = threshold

    def __call__(self, value: float) -> str:
        return "large" if value >= self.threshold else "small"


def main() -> None:
    first = FeatureVector(1.0, 2.0)
    second = FeatureVector(3.0, 4.0)
    print(f"Сумма векторов: {first + second}")
    print(f"Равны ли векторы: {first == second}")
    print(f"Сравнение с tuple: {first == (1.0, 2.0)}")

    classify = ThresholdClassifier(threshold=3.0)
    print(f"Предсказание для 2.5: {classify(2.5)}")
    print(f"Предсказание для 3.2: {classify(3.2)}")


if __name__ == "__main__":
    main()
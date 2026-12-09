"""Базовые классы, экземпляры и методы."""


class Observation:
    """Одно наблюдение с меткой и числовым значением."""

    source = "синтетический учебный набор"

    def __init__(self, label: str, value: float) -> None:
        self.label = label
        self.value = value

    def is_above(self, threshold: float) -> bool:
        return self.value > threshold

    def __repr__(self) -> str:
        return f"Observation(label={self.label!r}, value={self.value!r})"

    def __str__(self) -> str:
        return f"Класс {self.label}, измерение {self.value:.1f}"


def main() -> None:
    first = Observation("setosa", 1.4)
    second = Observation("versicolor", 4.2)
    print(repr(first))
    print(str(second))
    print(f"Значение выше порога: {second.is_above(3.0)}")
    print(f"Общий источник: {first.source}")
    print(f"Разные объекты: {first is not second}")


if __name__ == "__main__":
    main()
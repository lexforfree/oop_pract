"""Сравнение абстрактного класса и структурного протокола."""

from abc import ABC, ABCMeta, abstractmethod
from typing import Protocol


class DataSource(ABC):
    """Общий базовый класс для источников измерений."""

    def __init__(self, name: str) -> None:
        self.name = name

    @abstractmethod
    def read(self) -> list[float]:
        """Вернуть измерения источника."""

    def count(self) -> int:
        """Вернуть количество измерений."""
        return len(self.read())


class ListDataSource(DataSource):
    """Источник, который хранит значения в списке."""

    def __init__(self, name: str, values: list[float]) -> None:
        super().__init__(name)
        self._values = values

    def read(self) -> list[float]:
        return list(self._values)


class Readable(Protocol):
    """Минимальный протокол для объекта, умеющего читать числа."""

    def read(self) -> list[float]:
        """Вернуть последовательность измерений."""
        ...


class ExternalSensorLog:
    """Сторонний тип: не наследуется от DataSource."""

    def __init__(self, values: list[float]) -> None:
        self._values = values

    def read(self) -> list[float]:
        return list(self._values)


def mean(source: Readable) -> float:
    """Вычислить среднее для любого объекта с подходящим методом read."""
    values = source.read()
    if not values:
        raise ValueError("Нельзя вычислить среднее для пустого источника")
    return sum(values) / len(values)


def main() -> None:
    source = ListDataSource("аудитория", [20.0, 21.5, 19.5])
    external = ExternalSensorLog([18.0, 18.5])

    print(f"Источник: {source.name}; значений: {source.count()}")
    print(f"Среднее для ABC: {mean(source):.2f}")
    print(f"Среднее для стороннего класса: {mean(external):.2f}")
    print(f"Метакласс DataSource: {type(DataSource).__name__}")
    print(f"Является ли ABCMeta метаклассом DataSource: {isinstance(DataSource, ABCMeta)}")


if __name__ == "__main__":
    main()
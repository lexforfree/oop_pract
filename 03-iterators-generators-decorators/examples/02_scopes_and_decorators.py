"""Области видимости, декоратор и декораторы методов."""

from functools import wraps
from typing import Callable


def make_call_counter() -> Callable[[], int]:
    """Создать функцию-счетчик с замкнутым состоянием."""
    calls = 0

    def next_call() -> int:
        nonlocal calls
        calls += 1
        return calls

    return next_call


def count_calls(function):
    """Печатать порядковый номер вызова, сохраняя результат функции."""
    calls = 0

    @wraps(function)
    def wrapper(*args, **kwargs):
        nonlocal calls
        calls += 1
        print(f"Вызов {function.__name__}: {calls}")
        return function(*args, **kwargs)

    return wrapper


class Dataset:
    """Небольшой набор числовых оценок."""

    def __init__(self, values: list[float]) -> None:
        self._values = list(values)

    @classmethod
    def from_csv_row(cls, row: str) -> "Dataset":
        return cls([float(value) for value in row.split(",")])

    @staticmethod
    def is_valid_value(value: float) -> bool:
        return value >= 0

    @property
    def size(self) -> int:
        return len(self._values)

    @count_calls
    def mean(self) -> float:
        if not self._values:
            raise ValueError("Нельзя вычислить среднее пустого набора")
        return sum(self._values) / self.size


def main() -> None:
    counter = make_call_counter()
    print(f"Замыкание: {counter()}, {counter()}")

    dataset = Dataset.from_csv_row("1.0,2.0,3.0")
    print(f"Размер через property: {dataset.size}")
    print(f"Валидность через staticmethod: {Dataset.is_valid_value(2.0)}")
    print(f"Среднее: {dataset.mean():.2f}")


if __name__ == "__main__":
    main()
"""Ленивое формирование батчей из любого итерируемого источника."""

from collections.abc import Iterable, Iterator
from itertools import islice


def batches(values: Iterable[float], batch_size: int) -> Iterator[list[float]]:
    """Выдавать значения порциями, не материализуя весь источник."""
    if batch_size <= 0:
        raise ValueError("Размер батча должен быть положительным")
    iterator = iter(values)
    while batch := list(islice(iterator, batch_size)):
        yield batch


def synthetic_values(count: int) -> Iterator[float]:
    """Синтезировать поток простых числовых наблюдений."""
    for index in range(count):
        yield index / 10


def main() -> None:
    for batch_number, batch in enumerate(batches(synthetic_values(7), 3), start=1):
        print(f"Батч {batch_number}: {batch}")

    print(f"Пустой источник: {list(batches([], 2))}")
    try:
        list(batches([1.0], 0))
    except ValueError as error:
        print(f"Проверка размера: {error}")


if __name__ == "__main__":
    main()
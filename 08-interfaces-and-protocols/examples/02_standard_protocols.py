"""Демонстрация стандартных протоколов: итерация, длина и контекстный менеджер."""

from collections.abc import Iterable, Iterator
from contextlib import contextmanager
from typing import Protocol, runtime_checkable


class MeasurementSeries:
    """Небольшая коллекция измерений с поддержкой стандартных операций."""

    def __init__(self, values: list[float]) -> None:
        self._values = values

    def __len__(self) -> int:
        return len(self._values)

    def __iter__(self) -> Iterator[float]:
        return iter(self._values)

    def __getitem__(self, index: int) -> float:
        return self._values[index]


def describe(values: Iterable[float]) -> str:
    """Сформировать краткое описание любого итерируемого набора чисел."""
    materialized = list(values)
    if not materialized:
        return "данных нет"
    return f"значений: {len(materialized)}, сумма: {sum(materialized):.1f}"


@runtime_checkable
class HasName(Protocol):
    """Протокол с обязательным атрибутом name."""

    name: str


@contextmanager
def measurement_session(name: str) -> Iterator[str]:
    """Показать минимальную форму контекстного менеджера."""
    print(f"Начало сеанса: {name}")
    try:
        yield name
    finally:
        print(f"Завершение сеанса: {name}")


def main() -> None:
    series = MeasurementSeries([2.0, 3.5, 4.5])
    print(f"len(series): {len(series)}")
    print(f"series[1]: {series[1]}")
    print(f"Итерация: {list(series)}")
    print(f"Функция принимает Iterable: {describe(series)}")

    named_object = type("NamedObject", (), {"name": "проба"})()
    print(f"Проверка наличия name: {isinstance(named_object, HasName)}")

    with measurement_session("утренний сбор") as session_name:
        print(f"Получаем данные для: {session_name}")


if __name__ == "__main__":
    main()
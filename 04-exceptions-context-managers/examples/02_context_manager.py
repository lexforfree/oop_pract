"""Контекстные менеджеры класса и функции-декоратора."""

from contextlib import contextmanager
from time import perf_counter
from typing import Iterator


class DatasetSession:
    """Показать подготовку и гарантированное завершение сессии."""

    def __init__(self, name: str) -> None:
        self.name = name

    def __enter__(self) -> "DatasetSession":
        print(f"Открыта сессия: {self.name}")
        return self

    def __exit__(self, exception_type, exception, traceback) -> bool:
        print(f"Сессия закрыта: {self.name}")
        print(f"Исключение внутри блока: {exception_type is not None}")
        return False


@contextmanager
def timed_step(name: str) -> Iterator[None]:
    """Измерить длительность блока и вывести ее при любом исходе."""
    started = perf_counter()
    try:
        yield
    finally:
        print(f"Шаг {name} завершен за {perf_counter() - started:.6f} с")


def main() -> None:
    with DatasetSession("проверка train"):
        print("Проверяем несколько записей")

    try:
        with timed_step("демонстрация ошибки"):
            raise RuntimeError("пример сбоя")
    except RuntimeError as error:
        print(f"Ошибка не подавлена: {error}")


if __name__ == "__main__":
    main()
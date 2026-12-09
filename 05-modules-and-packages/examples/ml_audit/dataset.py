"""Модель наблюдения и генерация демонстрационных данных."""

from dataclasses import dataclass


@dataclass
class Observation:
    """Наблюдение с двумя условными признаками и меткой класса."""

    petal_length: float
    sepal_length: float
    label: str


def load_demo_dataset() -> list[Observation]:
    """Вернуть маленький синтетический набор для демонстрации API."""
    return [
        Observation(1.4, 5.1, "setosa"),
        Observation(1.5, 4.9, "setosa"),
        Observation(4.2, 6.0, "versicolor"),
    ]
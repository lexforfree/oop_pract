"""Простые сводные функции для меток датасета."""


def class_counts(labels: list[str]) -> dict[str, int]:
    """Подсчитать количество объектов каждого класса.

    Args:
        labels: Метки объектов набора.

    Returns:
        Словарь, где ключ — метка, а значение — количество.
    """
    counts: dict[str, int] = {}
    for label in labels:
        counts[label] = counts.get(label, 0) + 1
    return counts
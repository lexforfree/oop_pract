"""Пример комментариев типов и функций из legacy-кода."""


def class_counts(labels):
    # type: (list[str]) -> dict[str, int]
    """Подсчитать количество объектов по метке."""
    counts = {}  # type: dict[str, int]
    for label in labels:
        counts[label] = counts.get(label, 0) + 1
    return counts


if __name__ == "__main__":
    print(class_counts(["setosa", "setosa", "versicolor"]))
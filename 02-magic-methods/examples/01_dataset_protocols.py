"""Длина, истинность, индексирование и итерация собственной коллекции."""


class Dataset:
    """Упрощенная коллекция строк датасета."""

    def __init__(self, rows: list[dict[str, object]]) -> None:
        self._rows = list(rows)

    def __len__(self) -> int:
        return len(self._rows)

    def __bool__(self) -> bool:
        return len(self) > 0

    def __getitem__(self, index: int) -> dict[str, object]:
        return self._rows[index]

    def __iter__(self):
        return iter(self._rows)

    def __repr__(self) -> str:
        return f"Dataset(rows={len(self._rows)})"


def main() -> None:
    dataset = Dataset([
        {"petal_length": 1.4, "label": "setosa"},
        {"petal_length": 4.2, "label": "versicolor"},
    ])
    empty_dataset = Dataset([])
    print(f"Размер: {len(dataset)}")
    print(f"Первая запись: {dataset[0]}")
    print(f"Обход: {[row['label'] for row in dataset]}")
    print(f"Пустой набор истинен: {bool(empty_dataset)}")
    print(repr(dataset))


if __name__ == "__main__":
    main()
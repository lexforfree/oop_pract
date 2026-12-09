"""Моделирование записей и небольшого датасета классами."""


class Observation:
    """Одна строка учебного набора данных."""

    def __init__(self, features: dict[str, float], label: str) -> None:
        self.features = dict(features)
        self.label = label

    def mean_feature(self) -> float:
        if not self.features:
            raise ValueError("У записи должен быть хотя бы один признак")
        return sum(self.features.values()) / len(self.features)

    def __repr__(self) -> str:
        return f"Observation(features={self.features!r}, label={self.label!r})"


class Dataset:
    """Коллекция наблюдений с простыми сводными операциями."""

    def __init__(self, observations: list[Observation]) -> None:
        self.observations = list(observations)

    def class_counts(self) -> dict[str, int]:
        counts: dict[str, int] = {}
        for observation in self.observations:
            counts[observation.label] = counts.get(observation.label, 0) + 1
        return counts

    def __len__(self) -> int:
        return len(self.observations)


def main() -> None:
    dataset = Dataset([
        Observation({"petal_length": 1.4, "sepal_length": 5.1}, "setosa"),
        Observation({"petal_length": 1.5, "sepal_length": 4.9}, "setosa"),
        Observation({"petal_length": 4.2, "sepal_length": 6.0}, "versicolor"),
    ])
    print(f"Размер набора: {len(dataset)}")
    print(f"Частоты классов: {dataset.class_counts()}")
    print(f"Среднее признаков первой записи: {dataset.observations[0].mean_feature():.2f}")
    print(f"Представление записи: {dataset.observations[0]!r}")


if __name__ == "__main__":
    main()
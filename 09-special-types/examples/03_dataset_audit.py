"""Аудит игрушечного датасета классификации до обучения модели."""

from collections import ChainMap, Counter, defaultdict
from dataclasses import dataclass, field
from typing import Literal, TypedDict


class FlowerRecord(TypedDict):
    """Статическая форма одной строки табличного датасета."""

    features: dict[str, float]
    label: str
    split: Literal["train", "test"]


@dataclass
class DatasetReport:
    """Сводка по выбранной части датасета."""

    split: str
    feature: str
    class_counts: dict[str, int] = field(default_factory=dict)
    feature_means: dict[str, float] = field(default_factory=dict)
    imbalance_ratio: float = 0.0


RECORDS: list[FlowerRecord] = [
    {"features": {"petal_length": 1.4, "sepal_length": 5.1}, "label": "setosa", "split": "train"},
    {"features": {"petal_length": 1.5, "sepal_length": 4.9}, "label": "setosa", "split": "train"},
    {"features": {"petal_length": 1.3, "sepal_length": 5.0}, "label": "setosa", "split": "train"},
    {"features": {"petal_length": 4.2, "sepal_length": 6.0}, "label": "versicolor", "split": "train"},
    {"features": {"petal_length": 4.5, "sepal_length": 5.7}, "label": "versicolor", "split": "train"},
    {"features": {"petal_length": 5.2, "sepal_length": 6.5}, "label": "virginica", "split": "train"},
    {"features": {"petal_length": 1.4, "sepal_length": 5.0}, "label": "setosa", "split": "test"},
    {"features": {"petal_length": 4.4, "sepal_length": 6.1}, "label": "versicolor", "split": "test"},
    {"features": {"petal_length": 5.5, "sepal_length": 6.7}, "label": "virginica", "split": "test"},
]

DEFAULT_CONFIG = {"split": "train", "feature": "petal_length"}


def validate_records(records: list[FlowerRecord], feature: str) -> None:
    """Проверить минимальные условия для выбранного признака."""
    for row_number, record in enumerate(records, start=1):
        if record["split"] not in {"train", "test"}:
            raise ValueError(f"Строка {row_number}: неизвестная часть датасета")
        if not record["label"].strip():
            raise ValueError(f"Строка {row_number}: метка класса пуста")
        value = record["features"].get(feature)
        if not isinstance(value, (int, float)):
            raise ValueError(f"Строка {row_number}: нет числового признака {feature!r}")


def audit_dataset(records: list[FlowerRecord], split: str, feature: str) -> DatasetReport:
    """Посчитать баланс классов и среднее признака только для указанной части."""
    selected = [record for record in records if record["split"] == split]
    if not selected:
        raise ValueError(f"В части {split!r} нет записей")

    class_counts = Counter(record["label"] for record in selected)
    values_by_class: defaultdict[str, list[float]] = defaultdict(list)
    for record in selected:
        values_by_class[record["label"]].append(record["features"][feature])

    feature_means = {
        label: sum(values) / len(values)
        for label, values in values_by_class.items()
    }
    imbalance_ratio = max(class_counts.values()) / min(class_counts.values())

    return DatasetReport(
        split=split,
        feature=feature,
        class_counts=dict(class_counts),
        feature_means=feature_means,
        imbalance_ratio=imbalance_ratio,
    )


def main() -> None:
    # ChainMap задает порядок: параметры запуска, настройки эксперимента, defaults.
    command_line = {"split": "train"}
    experiment = {"feature": "petal_length"}
    config = ChainMap(command_line, experiment, DEFAULT_CONFIG)

    validate_records(RECORDS, config["feature"])
    report = audit_dataset(RECORDS, config["split"], config["feature"])

    total = sum(report.class_counts.values())
    print(f"Часть датасета: {report.split}; объектов: {total}")
    print(f"Признак: {report.feature}")
    print(f"Распределение классов: {Counter(report.class_counts)}")
    print(f"Отношение самого частого класса к редкому: {report.imbalance_ratio:.1f}")
    print("Среднее значение признака по классам:")
    for label, mean in report.feature_means.items():
        print(f"  {label}: {mean:.2f}")
    print("Тестовые строки не попали в статистику обучения.")


if __name__ == "__main__":
    main()

"""Точка входа пакета: python -m ml_audit."""

from .dataset import load_demo_dataset
from .metrics import class_counts


def main() -> None:
    """Показать краткий отчет по учебным данным."""
    rows = load_demo_dataset()
    print(f"Объектов: {len(rows)}")
    print(f"Классы: {class_counts([row.label for row in rows])}")


if __name__ == "__main__":
    main()
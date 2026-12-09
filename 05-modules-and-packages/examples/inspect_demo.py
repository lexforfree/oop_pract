"""Исследование функций, методов и атрибутов учебного пакета."""

import inspect

from ml_audit.dataset import Observation
from ml_audit.metrics import class_counts


def main() -> None:
    """Показать несколько безопасных возможностей модуля inspect."""
    observation = Observation(1.4, 5.1, "setosa")
    print(f"Объект функции: {inspect.isfunction(class_counts)}")
    print(f"Объект метода: {inspect.ismethod(observation.__repr__)}")
    print(f"Атрибуты экземпляра: {observation.__dict__}")
    print(f"Имена класса: {[name for name in dir(Observation) if not name.startswith('_')]} ")
    print("Исходник class_counts:")
    print(inspect.getsource(class_counts))


if __name__ == "__main__":
    main()
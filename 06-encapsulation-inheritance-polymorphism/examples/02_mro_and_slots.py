"""Миксины, MRO и ограничение атрибутов через __slots__."""


class LoggingMixin:
    """Добавить простое сообщение перед вызовом метода."""

    def predict(self, value: float) -> str:
        print(f"Лог: входное значение {value}")
        return super().predict(value)


class NamedMixin:
    """Добавить имя реализации для демонстрации совместного MRO."""

    def describe(self) -> str:
        return f"Модель {self.name}"


class BasePredictor:
    """Базовая реализация для кооперативного вызова super()."""

    def __init__(self, name: str) -> None:
        self.name = name

    def predict(self, value: float) -> str:
        return "large" if value >= 3.0 else "small"


class LoggedThresholdPredictor(LoggingMixin, NamedMixin, BasePredictor):
    """Предсказатель с логированием и описанием."""


class FeatureRecord:
    """Компактная запись фиксированного набора атрибутов."""

    __slots__ = ("name", "value")

    def __init__(self, name: str, value: float) -> None:
        self.name = name
        self.value = value


def main() -> None:
    predictor = LoggedThresholdPredictor("учебная модель")
    print(f"MRO: {[class_type.__name__ for class_type in LoggedThresholdPredictor.__mro__]}")
    print(predictor.describe())
    print(f"Предсказание: {predictor.predict(3.4)}")

    feature = FeatureRecord("petal_length", 3.4)
    print(f"Слот-запись: {feature.name}={feature.value}")
    try:
        feature.extra = "запрещенный атрибут"
    except AttributeError as error:
        print(f"Ограничение __slots__: {error}")


if __name__ == "__main__":
    main()
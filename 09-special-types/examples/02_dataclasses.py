"""Примеры dataclass для представления измерений и конфигурации анализа."""

from dataclasses import dataclass, field


@dataclass
class Measurement:
    """Изменяемая запись измерения с коллекцией тегов."""

    sensor: str
    value: float
    unit: str = "C"
    tags: list[str] = field(default_factory=list)

    def __post_init__(self) -> None:
        self.sensor = self.sensor.strip()
        if not self.sensor:
            raise ValueError("Имя датчика не должно быть пустым")

    def is_above(self, threshold: float) -> bool:
        """Проверить, выше ли измерение заданного порога."""
        return self.value > threshold


@dataclass(frozen=True)
class AnalysisConfig:
    """Неизменяемая конфигурация простого анализа измерений."""

    threshold: float
    window_size: int = 5

    def __post_init__(self) -> None:
        if self.window_size <= 0:
            raise ValueError("Размер окна должен быть положительным")


def main() -> None:
    first = Measurement(" датчик-1 ", 22.4, tags=["аудитория"])
    second = Measurement("датчик-1", 19.8)

    print(f"Автоматический repr: {first!r}")
    print(f"Нормализация имени: {first.sensor!r}")
    print(f"Проверка порога: {first.is_above(21.0)}")
    print(f"Сравнение dataclass по значениям: {first == second}")

    first.tags.append("утро")
    print(f"Теги первой записи: {first.tags}")
    print(f"Теги второй записи независимы: {second.tags}")

    config = AnalysisConfig(threshold=21.0, window_size=3)
    print(f"Конфигурация: {config}")
    try:
        config.threshold = 20.0
    except AttributeError as error:
        print(f"frozen=True запрещает присваивание: {error}")

    try:
        config_with_invalid_window = AnalysisConfig(threshold=21.0, window_size=0)
    except ValueError as error:
        print(f"Валидация конфигурации: {error}")

    try:
        Measurement("   ", 10.0)
    except ValueError as error:
        print(f"Проверка в __post_init__: {error}")

    # Аннотация не преобразует строку в число и сама не вызывает ошибку.
    unexpected = Measurement("датчик-2", "не число")  # type: ignore[arg-type]
    print(f"Аннотации не валидируют данные автоматически: {unexpected.value!r}")


if __name__ == "__main__":
    main()
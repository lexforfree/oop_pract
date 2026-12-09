"""Предметные исключения и цепочки причин при чтении значений."""


class DatasetError(Exception):
    """Базовая ошибка учебного датасета."""


class InvalidMeasurement(DatasetError):
    """Значение признака нельзя преобразовать в число."""


def parse_measurement(text: str, row_number: int) -> float:
    """Преобразовать текст и сохранить контекст ошибки."""
    try:
        return float(text)
    except (TypeError, ValueError) as error:
        raise InvalidMeasurement(
            f"Строка {row_number}: ожидалось число, получено {text!r}"
        ) from error


def main() -> None:
    raw_values = ["1.4", "4.2", "unknown"]
    parsed: list[float] = []
    for row_number, raw_value in enumerate(raw_values, start=1):
        try:
            value = parse_measurement(raw_value, row_number)
        except InvalidMeasurement as error:
            print(f"Запись отклонена: {error}")
            print(f"Исходная причина: {type(error.__cause__).__name__}")
        else:
            parsed.append(value)
        finally:
            print(f"Завершена обработка строки {row_number}")

    print(f"Принятые значения: {parsed}")


if __name__ == "__main__":
    main()
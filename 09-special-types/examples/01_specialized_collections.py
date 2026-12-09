"""Примеры специализированных типов и коллекций из стандартной библиотеки."""

from collections import ChainMap, Counter, OrderedDict, defaultdict, deque, namedtuple
from collections import UserDict, UserList, UserString
from typing import NotRequired, TypedDict


class Reading(TypedDict):
    """Статическое описание обычного словаря с измерением."""

    sensor: str
    value: float
    unit: NotRequired[str]


class UpperKeyDict(UserDict[str, int]):
    """Словарь-обертка, который сохраняет ключи в верхнем регистре."""

    def __setitem__(self, key: str, value: int) -> None:
        super().__setitem__(key.upper(), value)


class PositiveValues(UserList[float]):
    """Список-обертка с проверкой добавления одного значения."""

    def append(self, value: float) -> None:
        if value <= 0:
            raise ValueError("Значение должно быть положительным")
        super().append(value)


class TrimmedText(UserString):
    """Строковая обертка, удаляющая пробелы по краям при создании."""

    def __init__(self, value: str) -> None:
        super().__init__(value.strip())


def main() -> None:
    # TypedDict остается обычным словарем во время исполнения.
    reading: Reading = {"sensor": "датчик-1", "value": 21.4}
    print(f"TypedDict / dict: {reading['sensor']} = {reading['value']}")
    print(f"Обычный словарь: {isinstance(reading, dict)}")

    ReadingTuple = namedtuple("ReadingTuple", ["sensor", "value"])
    tuple_reading = ReadingTuple("датчик-2", 19.8)
    print(f"namedtuple по имени: {tuple_reading.sensor}")
    print(f"namedtuple как кортеж: {tuple_reading[1]}")

    recent = deque([20.0, 20.5], maxlen=3)
    recent.append(21.0)
    recent.append(21.5)
    print(f"Последние значения: {list(recent)}")
    recent.appendleft(19.5)
    print(f"Добавление слева: {list(recent)}")

    by_sensor: defaultdict[str, list[float]] = defaultdict(list)
    by_sensor["датчик-1"].append(20.0)
    by_sensor["датчик-1"].append(20.5)
    by_sensor["датчик-2"].append(18.5)
    print(f"Группировка defaultdict: {dict(by_sensor)}")

    labels = Counter(["норма", "высоко", "норма", "низко", "норма"])
    print(f"Частоты: {labels}")
    print(f"Самая частая метка: {labels.most_common(1)}")
    difference = Counter({"A": 1}) - Counter({"A": 3})
    print(f"Counter - отбрасывает неположительные результаты: {difference}")
    difference_with_negatives = Counter({"A": 1})
    difference_with_negatives.subtract(Counter({"A": 3}))
    print(f"Counter.subtract сохраняет отрицательные: {difference_with_negatives}")

    ordered = OrderedDict([("первый", 1), ("второй", 2)])
    ordered.move_to_end("первый")
    print(f"Явное перемещение ключа: {list(ordered.items())}")
    oldest = ordered.popitem(last=False)
    print(f"Удален первый элемент: {oldest}")

    defaults = {"unit": "C", "precision": 1}
    environment = {"precision": 2}
    command_line = {"unit": "K"}
    settings = ChainMap(command_line, environment, defaults)
    print(f"Настройка с наивысшим приоритетом: {settings['unit']}")
    print(f"Настройка из следующего слоя: {settings['precision']}")
    settings["precision"] = 3
    print(f"Запись меняет первый слой: {command_line}")

    wrapped_text = TrimmedText("  серия A  ")
    print(f"UserString: {wrapped_text!r}")

    wrapped_list = PositiveValues()
    wrapped_list.append(1.5)
    print(f"UserList: {wrapped_list}")
    try:
        wrapped_list.append(-1.0)
    except ValueError as error:
        print(f"Проверка UserList: {error}")

    normalized = UpperKeyDict()
    normalized["sensor-a"] = 4
    print(f"UserDict: {normalized.data}")


if __name__ == "__main__":
    main()
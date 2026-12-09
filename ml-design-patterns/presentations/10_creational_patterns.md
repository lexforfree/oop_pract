# Занятие 10: Порождающие паттерны проектирования

## Паттерны создания объектов в ML

---

## Цель занятия

Научиться отделять создание ML-компонентов от кода, который ими пользуется.

## Проблема: прямое создание объектов

```python
# Плохо: прямое создание в коде эксперимента
if model_type == "logistic_regression":
    model = LogisticRegression(random_state=42)
elif model_type == "decision_tree":
    model = DecisionTreeClassifier(random_state=42)
elif model_type == "random_forest":
    model = RandomForestClassifier(random_state=42)
# ... и так для каждой новой модели
```

**Проблемы:**
- Код дублируется
- Добавление новой модели требует изменения
- Сложно тестировать
- Нарушается принцип Open/Closed

## Порождающие паттерны

Паттерны, которые решают проблему создания объектов:

1. **Factory Method** — фабричный метод
2. **Builder** — строитель
3. **Abstract Factory** — абстрактная фабрика
4. **Prototype** — прототип

---

## 1. Factory Method (Фабричный метод)

### Определение

Определяет интерфейс для создания объекта, но позволяет подклассам решать, какой класс инстанцировать.

### Применение в ML

Создание моделей разных типов без изменения клиентского кода.

### Реализация

```python
class ModelFactory:
    _models = {
        "logistic_regression": LogisticRegression,
        "decision_tree": DecisionTreeClassifier,
    }

    @classmethod
    def create(cls, model_type: str, **kwargs):
        model_class = cls._models.get(model_type)
        if model_class is None:
            raise ValueError(f"Unknown model: {model_type}")
        return model_class(**kwargs)
```

### Использование

```python
model = ModelFactory.create("logistic_regression", random_state=42)
model = ModelFactory.create("decision_tree", max_depth=5)
```

### Преимущества

- Добавление новой модели — одна строка в словаре
- Клиентский код не зависит от конкретных классов
- Легко тестировать (можно подменить фабрику)

### Когда НЕ использовать

- Если у вас всего 1-2 типа объектов — проще создать напрямую
- Если объекты создаются редко и не планируется расширение
- Если простая функция решает задачу

### Альтернативы

- Простая фабричная функция `create_model(type, **kwargs)`
- Регистрация через декоратор `@register_model("type")`

---

## 2. Builder (Строитель)

### Определение

Позволяет пошагово создавать сложные объекты с валидацией параметров.

### Применение в ML

Сборка конфигурации эксперимента с множеством параметров.

### Реализация

```python
class ExperimentConfigBuilder:
    def __init__(self):
        self._model_type = "logistic_regression"
        self._test_size = 0.2
        self._random_state = 42
        # ...

    def model(self, model_type):
        self._model_type = model_type
        return self

    def test_size(self, size):
        self._test_size = size
        return self

    def build(self):
        # Валидация
        if not 0 < self._test_size < 1:
            raise ValueError("Invalid test_size")
        return ExperimentConfig(...)
```

### Использование

```python
config = (
    ExperimentConfigBuilder()
    .model("logistic_regression")
    .test_size(0.2)
    .metric("accuracy")
    .random_state(42)
    .build()
)
```

### Преимущества

- Fluent interface — читаемый код
- Валидация на этапе сборки
- Параметры можно задавать в любом порядке
- Легко добавить новые параметры

### Когда НЕ использовать

- Если объект имеет 1-2 параметра — проще использовать `__init__`
- Если параметры не требуют валидации
- Если объект создается один раз

### Альтернативы

- dataclass с дефолтными значениями
- NamedTuple для неизменяемых конфигураций
- Pydantic для валидации

---

## 3. Abstract Factory (Абстрактная фабрика)

### Определение

Предоставляет интерфейс для создания семейств связанных объектов без указания их конкретных классов.

### Применение в ML

Создание совместимых наборов компонентов (модель + препроцессор + evaluator).

### Реализация

```python
class AbstractMLFactory(ABC):
    @abstractmethod
    def create_model(self): pass

    @abstractmethod
    def create_preprocessor(self): pass

    @abstractmethod
    def create_evaluator(self): pass


class ClassicMLFactory(AbstractMLFactory):
    def create_model(self):
        return LogisticRegression(random_state=42)

    def create_preprocessor(self):
        return StandardScaler()

    def create_evaluator(self):
        return AccuracyEvaluator()
```

### Использование

```python
factory = ClassicMLFactory()
model = factory.create_model()
preprocessor = factory.create_preprocessor()
evaluator = factory.create_evaluator()
# Все компоненты совместимы
```

### Преимущества

- Гарантирует совместимость компонентов
- Легко создать новое семейство (например, FastMLFactory)
- Клиентский код работает с абстракциями

### Когда НЕ использовать

- Если компоненты не связаны между собой
- Если нужно только одно семейство объектов
- Если простая фабрика решает задачу

### Альтернативы

- Отдельные фабрики для каждого типа
- Dependency Injection контейнер

---

## 4. Prototype (Прототип)

### Определение

Позволяет создавать новые объекты путём копирования существующих.

### Применение в ML

Клонирование конфигураций экспериментов с небольшими изменениями.

### Реализация

```python
class ConfigPrototype:
    def __init__(self, config):
        self._config = config

    def clone(self, **changes):
        config_dict = self._config.__dict__.copy()
        config_dict.update(changes)
        return ExperimentConfig(**config_dict)
```

### Использование

```python
base_config = ExperimentConfigBuilder().model("lr").build()
prototype = ConfigPrototype(base_config)

variant1 = prototype.clone(test_size=0.3)  # Изменяем только test_size
variant2 = prototype.clone(metric="f1")    # Изменяем только metric
```

### Преимущества

- Быстрое создание похожих конфигураций
- Избегаем дублирования кода
- Легко экспериментировать с параметрами

### Когда НЕ использовать

- Если объекты создаются редко
- Если копирование дороже создания с нуля
- Если объекты не имеют похожих конфигураций

### Альтернативы

- `copy.deepcopy()` из стандартной библиотеки
- dataclasses.replace() для dataclass
- Фабричный метод с параметрами

---

## Сравнение паттернов

| Паттерн | Когда использовать | Пример в ML |
|---------|-------------------|-------------|
| Factory Method | Нужно создавать объекты одного типа с разными параметрами | Создание моделей |
| Builder | Объект имеет много параметров и требует валидации | Конфигурация эксперимента |
| Abstract Factory | Нужно создавать семейства связанных объектов | Модель + препроцессор |
| Prototype | Нужно создавать копии объектов с изменениями | Клонирование конфигураций |

---

## Практическое задание

1. Добавьте новую модель (RandomForest) в ModelFactory
2. Создайте конфигурацию через Builder с валидацией
3. Реализуйте новое семейство компонентов (FastMLFactory)
4. Создайте несколько вариантов конфигурации через Prototype

---

## Итоги

- Порождающие паттерны отделяют создание объектов от использования
- Factory Method — для создания объектов одного типа
- Builder — для сложных объектов с валидацией
- Abstract Factory — для семейств связанных объектов
- Prototype — для копирования объектов с изменениями
- Паттерны делают код гибким и расширяемым

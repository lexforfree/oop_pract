# Паттерны проектирования в Machine Learning

Полный курс занятий 10-12

---

# Оглавление

1. [Введение в Machine Learning](#введение-в-machine-learning)
2. [Занятие 10: Порождающие паттерны](#занятие-10-порождающие-паттерны)
3. [Занятие 11: Поведенческие паттерны](#занятие-11-поведенческие-паттерны)
4. [Занятие 12: Структурные паттерны](#занятие-12-структурные-паттерны)

---

# Введение в Machine Learning

## Паттерны проектирования в ML

---

## Что такое Machine Learning?

**Machine Learning (ML)** — раздел искусственного интеллекта, изучающий методы построения алгоритмов, способных обучаться.

### Традиционное программирование vs ML

**Традиционное программирование:**
```
Данные + Правила → Ответ
```

**Machine Learning:**
```
Данные + Ответы → Правила (Модель)
```

## Базовый ML-пайплайн

```
┌─────────────┐    ┌──────────────┐    ┌─────────────┐    ┌─────────────┐
│  Сбор данных │ → │ Предобработка │ → │ Обучение    │ → │ Оценка      │
└─────────────┘    └──────────────┘    └─────────────┘    └─────────────┘
```

## Этапы ML-пайплайна

### 1. Сбор данных
- Получение данных из различных источников
- Формирование датасета
- Разделение на train/test

### 2. Предобработка
- Очистка данных (удаление пропусков, выбросов)
- Масштабирование признаков
- Кодирование категориальных переменных

### 3. Обучение модели
- Выбор алгоритма (Logistic Regression, Decision Tree, etc.)
- Обучение на тренировочных данных
- Настройка гиперпараметров

### 4. Оценка качества
- Предсказание на тестовых данных
- Расчёт метрик (accuracy, F1, etc.)
- Анализ результатов

## Пример: Классификация цветов Iris

**Задача:** определить вид ириса по размерам лепестков и чашелистиков.

**Данные:**
- Признаки: длина/ширина чашелистика, длина/ширина лепестка (4 числа)
- Целевая переменная: вид ириса (setosa, versicolor, virginica)

**Процесс:**
1. Загружаем датасет Iris
2. Разделяем на train/test (80%/20%)
3. Обучаем модель (например, Logistic Regression)
4. Предсказываем на test
5. Считаем accuracy

## Зачем нужны паттерны в ML?

ML-системы становятся сложными:
- Много этапов обработки данных
- Разные модели и метрики
- Необходимость логирования и мониторинга
- Требуется переиспользование кода

**Паттерны проектирования** помогают:
- Организовать код
- Упростить добавление новых компонентов
- Сделать систему тестируемой
- Уменьшить связность между частями

## Что будем изучать

### Занятие 10: Порождающие паттерны
- Как создавать модели и конфигурации
- Factory, Builder, Abstract Factory, Prototype

### Занятие 11: Поведенческие паттерны
- Как организовать взаимодействие компонентов
- Strategy, Observer, Chain of Responsibility, State

### Занятие 12: Структурные паттерны
- Как объединять компоненты и добавлять поведение
- Adapter, Decorator, Facade, Proxy, Composite

---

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

---

# Занятие 11: Поведенческие паттерны проектирования

## Паттерны взаимодействия объектов в ML

---

## Цель занятия

Научиться организовывать взаимодействие компонентов ML-пайплайна и делать алгоритмы взаимозаменяемыми.

## Проблема: жёсткие связи в коде

```python
# Плохо: жёстко зашитая логика
def evaluate(y_true, y_pred, metric_type):
    if metric_type == "accuracy":
        return (y_true == y_pred).mean()
    elif metric_type == "f1":
        # сложный расчёт F1
        ...
    elif metric_type == "precision":
        # сложный расчёт precision
        ...
    # ... и так для каждой метрики
```

**Проблемы:**
- Огромный if/elif
- Сложно добавить новую метрику
- Код сложно тестировать
- Нарушается принцип Open/Closed

## Поведенческие паттерны

Паттерны, которые решают проблему взаимодействия объектов:

1. **Strategy** — стратегия
2. **Observer** — наблюдатель
3. **Chain of Responsibility** — цепочка обязанностей
4. **State** — состояние

---

## 1. Strategy (Стратегия)

### Определение

Определяет семейство алгоритмов, инкапсулирует каждый и делает их взаимозаменяемыми.

### Применение в ML

Выбор метрики оценки модели (accuracy, F1, precision, etc.).

### Реализация

```python
class MetricStrategy(Protocol):
    def calculate(self, y_true, y_pred) -> float:
        pass


class AccuracyStrategy:
    def calculate(self, y_true, y_pred) -> float:
        return (y_true == y_pred).mean()


class F1Strategy:
    def calculate(self, y_true, y_pred) -> float:
        return f1_score(y_true, y_pred, average="weighted")


class Evaluator:
    def __init__(self, strategy: MetricStrategy):
        self._strategy = strategy

    def evaluate(self, y_true, y_pred):
        return self._strategy.calculate(y_true, y_pred)
```

### Использование

```python
evaluator = Evaluator(AccuracyStrategy())
score = evaluator.evaluate(y_true, y_pred)

# Смена метрики
evaluator.set_strategy(F1Strategy())
score = evaluator.evaluate(y_true, y_pred)
```

### Преимущества

- Добавление новой метрики — новый класс
- Легко тестировать каждую стратегию отдельно
- Клиентский код не меняется при добавлении стратегий

### Когда НЕ использовать

- Если алгоритм используется только один раз
- Если алгоритмы не планируются расширяться
- Если простой if/elif решает задачу

### Альтернативы

- Функция с параметром `metric_type`
- Словарь функций `metrics = {"accuracy": calc_accuracy, ...}`
- Enum с лямбда-функциями

---

## 2. Observer (Наблюдатель)

### Определение

Определяет зависимость "один ко многим" так, что при изменении состояния одного объекта все зависимые оповещаются.

### Применение в ML

Уведомление компонентов о событиях эксперимента (старт, обучение, завершение).

### Реализация

```python
class Observer(ABC):
    @abstractmethod
    def update(self, event):
        pass


class Subject(ABC):
    def __init__(self):
        self._observers = []

    def subscribe(self, observer):
        self._observers.append(observer)

    def notify(self, event):
        for observer in self._observers:
            observer.update(event)


class ConsoleObserver(Observer):
    def update(self, event):
        print(f"[{event.timestamp}] {event.type}")


class JsonMetricsObserver(Observer):
    def update(self, event):
        if event.type == "evaluation_finished":
            save_to_json(event.data)
```

### Использование

```python
runner = ExperimentRunner()
runner.subscribe(ConsoleObserver())
runner.subscribe(JsonMetricsObserver("metrics.json"))
runner.subscribe(SimpleTracker())

runner.run(config)  # Все наблюдатели получат уведомления
```

### Преимущества

- Компоненты не знают друг о друге
- Легко добавить нового наблюдателя
- Слабая связность системы

### Когда НЕ использовать

- Если уведомления нужны только в одном месте
- Если система простая и не требует расширения
- Если прямые вызовы проще и понятнее

### Альтернативы

- Прямые вызовы callback-функций
- Pub/Sub системы (Redis, RabbitMQ)
- Event bus с декораторами

---

## 3. Chain of Responsibility (Цепочка обязанностей)

### Определение

Передаёт запрос по цепочке обработчиков, пока один из них не обработает запрос.

### Применение в ML

Валидация данных (проверка схемы, пропусков, баланса классов).

### Реализация

```python
class ValidationHandler(ABC):
    def __init__(self):
        self._next = None

    def set_next(self, handler):
        self._next = handler
        return handler

    def handle(self, data):
        result = self._validate(data)
        if not result.is_valid:
            return result
        if self._next:
            return self._next.handle(data)
        return ValidationResult(True)


class SchemaCheck(ValidationHandler):
    def _validate(self, data):
        if not isinstance(data, pd.DataFrame):
            return ValidationResult(False, "Not a DataFrame")
        return ValidationResult(True)


class MissingValuesCheck(ValidationHandler):
    def _validate(self, data):
        if data.isnull().any().any():
            return ValidationResult(False, "Has missing values")
        return ValidationResult(True)
```

### Использование

```python
validator = SchemaCheck()
validator.set_next(MissingValuesCheck()).set_next(TargetCheck())

result = validator.handle(data)
if not result.is_valid:
    print(f"Error: {result.error_message}")
```

### Преимущества

- Каждая проверка независима
- Легко добавить/убрать проверку
- Легко изменить порядок проверок

### Когда НЕ использовать

- Если проверок мало (1-2) — проще вызвать последовательно
- Если проверки зависят друг от друга
- Если порядок проверок фиксирован

### Альтернативы

- Последовательный вызов функций
- Декораторы для валидации
- Pydantic для сложной валидации

---

## 4. State (Состояние)

### Определение

Позволяет объекту менять своё поведение при изменении внутреннего состояния.

### Применение в ML

Управление жизненным циклом эксперимента (Created → Validating → Training → Completed).

### Реализация

```python
class ExperimentState(ABC):
    @abstractmethod
    def start_validation(self, experiment): pass
    @abstractmethod
    def start_training(self, experiment): pass
    # ...


class CreatedState(ExperimentState):
    def start_validation(self, experiment):
        experiment.transition_to(ExperimentStatus.VALIDATING)

    def start_training(self, experiment):
        raise ValueError("Cannot start training from Created")


class TrainingState(ExperimentState):
    def start_training(self, experiment):
        raise ValueError("Already training")

    def start_evaluation(self, experiment):
        experiment.transition_to(ExperimentStatus.EVALUATING)
```

### Использование

```python
experiment = Experiment("exp_001")
state = ExperimentStateManager.get_state(ExperimentStatus.CREATED)

state.start_validation(experiment)  # OK
state.start_training(experiment)    # Error: wrong state
```

### Преимущества

- Запрещает некорректные переходы
- Поведение инкапсулировано в состояниях
- Легко добавить новое состояние

### Когда НЕ использовать

- Если у объекта мало состояний (1-2)
- Если переходы простые и не требуют контроля
- Если поведение не меняется между состояниями

### Альтернативы

- Enum с проверками в коде
- Флаги статуса (`is_training`, `is_completed`)
- Простая машина состояний на словаре

---

## Сравнение паттернов

| Паттерн | Когда использовать | Пример в ML |
|---------|-------------------|-------------|
| Strategy | Нужно менять алгоритм | Выбор метрики |
| Observer | Нужно оповещать многие объекты | Логирование событий |
| Chain | Нужно обрабатывать запрос последовательно | Валидация данных |
| State | Объект имеет разные состояния и поведение | Жизненный цикл эксперимента |

---

## Практическое задание

1. Добавьте новую стратегию метрики (Precision)
2. Создайте собственного наблюдателя (EmailNotifier)
3. Соберите цепочку валидации из 4 проверок
4. Реализуйте новое состояние эксперимента (PAUSED)

---

## Итоги

- Поведенческие паттерны организуют взаимодействие объектов
- Strategy — взаимозаменяемые алгоритмы
- Observer — уведомление подписчиков
- Chain — последовательная обработка
- State — поведение зависит от состояния
- Паттерны делают код гибким и расширяемым

---

# Занятие 12: Структурные паттерны проектирования

## Паттерны композиции и интеграции в ML

---

## Цель занятия

Научиться объединять компоненты ML-системы, подключать внешние библиотеки и добавлять поведение без изменения исходного кода.

## Проблема: сложная интеграция компонентов

```python
# Плохо: прямое использование внешней библиотеки с несовместимым интерфейсом
external_model = ExternalLibraryModel()
# Наш пайплайн ожидает fit() и predict()
# А внешняя библиотека имеет train_model() и infer()

# Приходится адаптировать в каждом месте использования
def train_and_predict(external_model, X, y):
    external_model.train_model(X, y)  # несовместимый метод
    return external_model.infer(X)     # несовместимый метод
```

**Проблемы:**
- Несовместимые интерфейсы
- Дублирование кода адаптации
- Сложно тестировать
- Жёсткие связи между компонентами

## Структурные паттерны

Паттерны, которые решают проблему композиции и интеграции объектов:

1. **Adapter** — адаптер
2. **Decorator** — декоратор
3. **Facade** — фасад
4. **Proxy** — заместитель
5. **Composite** — компоновщик

---

## 1. Adapter (Адаптер)

### Определение

Позволяет объектам с несовместимыми интерфейсами работать вместе.

### Применение в ML

Интеграция внешних ML-библиотек с несовместимыми интерфейсами.

### Реализация

```python
class ExternalModel:
    def train_model(self, features, labels):
        pass

    def infer(self, features):
        pass


class ExternalModelAdapter:
    def __init__(self, external_model):
        self._external = external_model

    def fit(self, X, y):
        self._external.train_model(X, y)

    def predict(self, X):
        return self._external.infer(X)
```

### Использование

```python
external = ExternalLibraryModel()
adapter = ExternalModelAdapter(external)

# Теперь можно использовать как обычную модель
adapter.fit(X_train, y_train)
predictions = adapter.predict(X_test)
```

### Преимущества

- Внешний код не меняется
- Клиентский код работает с единым интерфейсом
- Легко добавить адаптер для новой библиотеки

### Когда НЕ использовать

- Если можно изменить внешний код
- Если интерфейсы уже совместимы
- Если адаптация нужна только в одном месте

### Альтернативы

- Наследование от внешнего класса
- Обёртка-функция `adapt_external(model)`
- Duck typing — если методы совпадают

---

## 2. Decorator (Декоратор)

### Определение

Динамически добавляет объекту новые обязанности без изменения его класса.

### Применение в ML

Добавление логирования, измерения времени, повторов к функциям пайплайна.

### Реализация

```python
def timed(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        print(f"{func.__name__} took {time.time() - start:.4f}s")
        return result
    return wrapper


def log_call(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__}")
        result = func(*args, **kwargs)
        print(f"{func.__name__} returned {result}")
        return result
    return wrapper
```

### Использование

```python
@timed
@log_call
def train_model(X, y):
    model.fit(X, y)
    return model

# Композиция декораторов
@log_call
@timed
def evaluate_model(model, X, y):
    return model.score(X, y)
```

### Преимущества

- Не меняет исходный код
- Декораторы можно комбинировать
- Повторное использование поведения

### Когда НЕ использовать

- Если поведение нужно добавить только один раз
- Если проще изменить исходный код
- Если декораторы делают код нечитаемым

### Альтернативы

- Контекстные менеджеры (`with`)
- Mixin классы
- Прямое добавление методов в класс

---

## 3. Facade (Фасад)

### Определение

Предоставляет простой интерфейс к сложной подсистеме.

### Применение в ML

Единый метод для запуска полного ML-эксперимента.

### Реализация

```python
class ExperimentFacade:
    def __init__(self):
        self._loader = DataLoader()
        self._validator = DataValidator()
        self._factory = ModelFactory()
        self._evaluator = Evaluator()
        self._tracker = ExperimentTracker()

    def run(self, dataset_name, model_type, metric):
        # Загрузка
        data = self._loader.load(dataset_name)
        
        # Валидация
        self._validator.validate(data)
        
        # Создание модели
        model = self._factory.create(model_type)
        
        # Обучение
        model.fit(data.X_train, data.y_train)
        
        # Оценка
        score = self._evaluator.evaluate(model, data.X_test, data.y_test)
        
        # Логирование
        self._tracker.log(dataset_name, model_type, score)
        
        return score
```

### Использование

```python
facade = ExperimentFacade()
result = facade.run("iris", "logistic_regression", "accuracy")

# Вместо множества вызовов:
# data = loader.load("iris")
# validator.validate(data)
# model = factory.create("logistic_regression")
# model.fit(data.X_train, data.y_train)
# score = evaluator.evaluate(model, data.X_test, data.y_test)
# tracker.log(...)
```

### Преимущества

- Простой интерфейс для сложной системы
- Скрывает сложность реализации
- Легко изменить внутреннюю реализацию

### Когда НЕ использовать

- Если система простая
- Если нужен доступ к отдельным компонентам
- Если фасад скрывает важную функциональность

### Альтернативы

- Модуль с функциями `run_experiment()`
- Pipeline/Workflow библиотеки (Prefect, Airflow)
- Service layer в архитектуре

---

## 4. Proxy (Заместитель)

### Определение

Предоставляет суррогатный объект, управляющий доступом к другому объекту.

### Применение в ML

Ленивая загрузка моделей, кэширование результатов, контроль доступа.

### Реализация (Lazy Loading)

```python
class LazyModelProxy:
    def __init__(self, filepath):
        self._filepath = filepath
        self._model = None
        self._loaded = False

    def _load(self):
        if not self._loaded:
            with open(self._filepath, "rb") as f:
                self._model = pickle.load(f)
            self._loaded = True
        return self._model

    def predict(self, X):
        model = self._load()
        return model.predict(X)
```

### Реализация (Caching)

```python
class CachedModelProxy:
    def __init__(self, model):
        self._model = model
        self._cache = {}

    def predict(self, X):
        key = tuple(X.flatten())
        if key not in self._cache:
            self._cache[key] = self._model.predict(X)
        return self._cache[key]
```

### Использование

```python
# Lazy loading
model = LazyModelProxy("large_model.pkl")
# Модель загрузится только при первом predict()
predictions = model.predict(X)

# Caching
cached_model = CachedModelProxy(model)
pred1 = cached_model.predict(X)  # вычисляется
pred2 = cached_model.predict(X)  # берётся из кэша
```

### Преимущества

- Отложенная загрузка экономит ресурсы
- Кэширование ускоряет повторные вызовы
- Контроль доступа к объекту

### Когда НЕ использовать

- Если объект небольшой и быстро создаётся
- Если кэширование не даёт выигрыша
- Если прямой доступ проще

### Альтернативы

- `@lru_cache` декоратор для кэширования
- `@property` для ленивой инициализации
- Asyncio для асинхронной загрузки

---

## 5. Composite (Компоновщик)

### Определение

Объединяет объекты в древовидные структуры для работы с ними как с единым целым.

### Применение в ML

Пайплайн предобработки данных из нескольких шагов.

### Реализация

```python
class PreprocessingStep(Protocol):
    def transform(self, X):
        pass


class FillMissingValues:
    def transform(self, X):
        imputer = SimpleImputer()
        return imputer.fit_transform(X)


class StandardScalerStep:
    def transform(self, X):
        scaler = StandardScaler()
        return scaler.fit_transform(X)


class PreprocessingPipeline:
    def __init__(self):
        self._steps = []

    def add_step(self, step):
        self._steps.append(step)
        return self

    def transform(self, X):
        data = X
        for step in self._steps:
            data = step.transform(data)
        return data
```

### Использование

```python
pipeline = (
    PreprocessingPipeline()
    .add_step(FillMissingValues())
    .add_step(StandardScalerStep())
    .add_step(FeatureSelector([0, 1]))
)

X_processed = pipeline.transform(X)
```

### Преимущества

- Отдельный шаг и пайплайн имеют один интерфейс
- Легко добавить/убрать шаг
- Легко изменить порядок шагов

### Когда НЕ использовать

- Если шаги не имеют общего интерфейса
- Если пайплайн простой (1-2 шага)
- Если порядок шагов фиксирован

### Альтернативы

- Список функций `steps = [step1, step2, step3]`
- scikit-learn Pipeline
- Sequential вызовы методов

---

## Сравнение паттернов

| Паттерн | Когда использовать | Пример в ML |
|---------|-------------------|-------------|
| Adapter | Несовместимые интерфейсы | Интеграция внешней библиотеки |
| Decorator | Нужно добавить поведение без изменения кода | Логирование, замер времени |
| Facade | Сложная подсистема нужен простой интерфейс | Запуск эксперимента |
| Proxy | Нужно контролировать доступ к объекту | Lazy loading, кэширование |
| Composite | Нужно работать с деревом объектов | Пайплайн предобработки |

---

## Практическое задание

1. Создайте адаптер для внешней модели с методами `train()` и `classify()`
2. Добавьте декоратор для измерения памяти
3. Реализуйте фасад для запуска эксперимента с разными датасетами
4. Создайте прокси с логированием всех вызовов
5. Соберите пайплайн из 5 шагов предобработки

---

## Итоги

- Структурные паттерны организуют композицию объектов
- Adapter — интеграция несовместимых интерфейсов
- Decorator — добавление поведения без изменения кода
- Facade — простой интерфейс к сложной системе
- Proxy — контроль доступа к объекту
- Composite — работа с деревьями объектов
- Паттерны делают код гибким и переиспользуемым

---

## Финальный пример: объединение всех паттернов

```python
# Используем все три группы паттернов
from ml_patterns.structural.facade import ExperimentFacade

facade = ExperimentFacade.default()

result = facade.run(
    dataset_name="iris",
    model_type="logistic_regression",
    metric="accuracy",
)

print(result)
# {
#     "experiment_id": "...",
#     "model": "logistic_regression",
#     "metric": "accuracy",
#     "score": 0.95,
#     "duration_seconds": 0.123,
#     "status": "completed",
# }
```

**Под капотом:**
- Creational: Factory создаёт модель, Builder собирает конфигурацию
- Behavioral: Strategy выбирает метрику, Observer логирует события
- Structural: Facade скрывает сложность, Adapter интегрирует компоненты

---

# Заключение

## Резюме курса

Мы изучили 12 паттернов проектирования в контексте ML-систем:

### Порождающие паттерны (4)
- Factory Method — создание объектов
- Builder — сложная сборка с валидацией
- Abstract Factory — семейства компонентов
- Prototype — клонирование объектов

### Поведенческие паттерны (4)
- Strategy — взаимозаменяемые алгоритмы
- Observer — уведомление подписчиков
- Chain of Responsibility — последовательная обработка
- State — поведение в зависимости от состояния

### Структурные паттерны (4)
- Adapter — интеграция несовместимых интерфейсов
- Decorator — добавление поведения
- Facade — простой интерфейс к сложной системе
- Proxy — контроль доступа
- Composite — работа с деревьями объектов

## Ключевые принципы

1. **Не используйте паттерн ради паттерна** — каждый паттерн должен решать реальную проблему
2. **Знайте когда НЕ использовать** — простые решения часто лучше
3. **Соблюдайте принципы SOLID** — паттерны помогают, но не заменяют их
4. **Тестируйте** — паттерны должны упрощать тестирование, а не усложнять
5. **Документируйте** — почему выбран конкретный паттерн

## Рекомендации по изучению

- Практикуйтесь на реальных задачах
- Изучайте исходный код популярных ML-библиотек
- Читайте "Design Patterns" GoF
- Применяйте паттерны осознанно

---

*Курс подготовлен для занятий 10-12 по паттернам проектирования в контексте Machine Learning.*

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

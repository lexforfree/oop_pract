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
    return external_model.infer(X)     # несовместный метод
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

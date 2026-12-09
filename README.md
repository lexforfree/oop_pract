# Материалы практических занятий по Python и ООП

Материалы рассчитаны на студентов направления «Искусственный интеллект и анализ данных». Примеры постепенно связывают темы ООП с подготовкой данных, статистикой и простыми ML-сценариями; сторонние ML-библиотеки для занятий 1–9 не требуются.

## Занятия 1–7

Каждая папка содержит `presentation.md`, `lecturer-notes.md` и каталог с примерами. Презентации можно открыть как Markdown или собрать в PDF.

| Тема | Папка |
|---|---|
| 1. Введение в ООП | `01-oop-introduction/` |
| 2. Магические методы | `02-magic-methods/` |
| 3. Итераторы, генераторы и декораторы | `03-iterators-generators-decorators/` |
| 4. Исключения и менеджеры контекста | `04-exceptions-context-managers/` |
| 5. Пользовательские модули и пакеты | `05-modules-and-packages/` |
| 6. Инкапсуляция, наследование и полиморфизм | `06-encapsulation-inheritance-polymorphism/` |
| 7. Аннотации типов | `07-type-annotations/` |

## Запуск примеров через uv

Примеры в занятиях 1–7 используют стандартную библиотеку Python, поэтому запускаются без установки дополнительных пакетов:

```bash
uv run python 01-oop-introduction/examples/01_classes_and_objects.py
uv run python 01-oop-introduction/examples/02_dataset_objects.py
uv run python 02-magic-methods/examples/01_dataset_protocols.py
uv run python 02-magic-methods/examples/02_callable_and_comparison.py
uv run python 03-iterators-generators-decorators/examples/01_streaming_batches.py
uv run python 03-iterators-generators-decorators/examples/02_scopes_and_decorators.py
uv run python 04-exceptions-context-managers/examples/01_data_errors.py
uv run python 04-exceptions-context-managers/examples/02_context_manager.py
uv run --directory 05-modules-and-packages/examples python -m ml_audit
uv run --directory 05-modules-and-packages/examples python inspect_demo.py
uv run python 06-encapsulation-inheritance-polymorphism/examples/01_predictors.py
uv run python 06-encapsulation-inheritance-polymorphism/examples/02_mro_and_slots.py
uv run python 07-type-annotations/examples/01_typed_pipeline.py
uv run python 07-type-annotations/examples/legacy_types.py
```

Если нужен конкретный интерпретатор, добавьте его явно, например `uv run --python 3.14 ...`. Тема 5 содержит пакет `ml_audit`; `--directory` задает каталог, из которого запускается Python.

```bash
uv run --directory 05-modules-and-packages/examples python -m ml_audit
```

Если скрипту понадобится сторонняя библиотека, передайте ее через `--with`. `uv` установит пакет во временное окружение для этой команды, не добавляя его в зависимости проекта:

```bash
uv run --with pandas python path/to/example.py
```

Для нескольких пакетов используйте повторяющийся `--with`. Например, статическую проверку примера темы 7 можно выполнить так:

```bash
uv run --with mypy mypy 07-type-annotations/examples/01_typed_pipeline.py
uv run --with pandas --with scikit-learn python path/to/example.py
```

Не добавляйте `--with` для модулей стандартной библиотеки (`collections`, `dataclasses`, `typing`, `itertools` и других): они уже входят в Python.

## Сборка презентаций в PDF

Для PDF нужен установленный Marp CLI (Node.js-инструмент, не Python-пакет). Если команда `marp` доступна в системе:

```bash
marp --pdf --allow-local-files 01-oop-introduction/presentation.md -o 01-oop-introduction/presentation.pdf
```

Для остальных презентаций замените путь к Markdown и PDF-файлу на папку нужного занятия.

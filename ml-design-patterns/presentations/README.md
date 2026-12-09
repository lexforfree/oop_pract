# Презентации курса "Паттерны проектирования в ML"

## Структура

- `00_ml_introduction.md` — Введение в Machine Learning
- `10_creational_patterns.md` — Порождающие паттерны (занятие 10)
- `11_behavioral_patterns.md` — Поведенческие паттерны (занятие 11)
- `12_structural_patterns.md` — Структурные паттерны (занятие 12)
- `complete_course.md` — Полный курс в одном файле

## Конвертация в PDF

### Вариант 1: Pandoc (рекомендуется)

Установите pandoc:
```bash
# Ubuntu/Debian
sudo apt-get install pandoc

# macOS
brew install pandoc

# Windows
# Скачайте с https://pandoc.org/installing.html
```

Конвертация:
```bash
# Конвертация отдельного занятия
pandoc 10_creational_patterns.md -o 10_creational_patterns.pdf

# Конвертация полного курса
pandoc complete_course.md -o complete_course.pdf

# С настройками шрифтов и отступов
pandoc complete_course.md -o complete_course.pdf --pdf-engine=xelatex -V geometry:margin=1in
```

### Вариант 2: Typst (современная альтернатива)

Установите typst:
```bash
# Linux/macOS
curl -fsSL https://typst.app/install.sh | sh

# Или через cargo
cargo install typst-cli
```

Конвертация:
```bash
typst compile complete_course.md --pdf complete_course.pdf
```

### Вариант 3: Онлайн-конвертеры

- https://www.markdowntopdf.com/
- https://cloudconvert.com/md-to-pdf
- https://dillinger.io/ (экспорт в PDF)

### Вариант 4: Python (weasyprint)

```bash
pip install weasyprint markdown
```

```python
import markdown
from weasyprint import HTML

with open('complete_course.md', 'r') as f:
    md_content = f.read()

html_content = markdown.markdown(md_content)
HTML(string=html_content).write_pdf('complete_course.pdf')
```

## Рекомендации

Для лучшего результата используйте **Pandoc** с LaTeX:
```bash
pandoc complete_course.md \
  -o complete_course.pdf \
  --pdf-engine=xelatex \
  -V geometry:margin=1in \
  -V fontsize=12pt \
  --toc \
  --toc-depth=2
```

Это создаст PDF с:
- Отступами 1 дюйм
- Размером шрифта 12pt
- Оглавлением
- Поддержкой русского языка

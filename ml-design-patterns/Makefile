.PHONY: test lint mypy lesson-1 lesson-2 lesson-3 build

build:
	docker compose build

test:
	docker compose run --rm app pytest

lint:
	docker compose run --rm app ruff check .

mypy:
	docker compose run --rm app mypy src

lesson-1:
	docker compose run --rm app python -m examples.lesson_01_creational

lesson-2:
	docker compose run --rm app python -m examples.lesson_02_behavioral

lesson-3:
	docker compose run --rm app python -m examples.lesson_03_structural

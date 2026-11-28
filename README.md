# Task Tracker API

REST API для управления задачами, разработанный на Python с использованием FastAPI и PostgreSQL.

Проект демонстрирует основные принципы backend-разработки: CRUD-операции, работу с базой данных, миграции, автоматизированное тестирование и контейнеризацию.

## Возможности

- Создание задач.
- Получение списка задач.
- Получение задачи по ID.
- Обновление задач.
- Удаление задач.
- Фильтрация задач по статусу.
- Хранение данных в PostgreSQL.
- Миграции базы данных через Alembic.
- Автоматизированное тестирование через pytest.
- Запуск приложения через Docker Compose.

## Используемые технологии

- Python 3.12+
- FastAPI
- SQLAlchemy
- PostgreSQL 18
- Alembic
- Pydantic Settings
- uv
- Docker и Docker Compose
- pytest
- Black
- isort
- mypy
- Ruff

## Структура проекта

```text
TaskList/
├── alembic/
│   └── versions/
├── app/
│   ├── api/
│   ├── core/
│   ├── db/
│   ├── models/
│   ├── schemas/
│   ├── services/
│   └── main.py
├── tests/
│   ├── conftest.py
│   └── ...
├── .env.example
├── .gitignore
├── alembic.ini
├── compose.yaml
├── Dockerfile
├── pyproject.toml
├── uv.lock
└── README.md
```

## Требования

Для запуска проекта необходимы:

- Git
- Docker Desktop с поддержкой Docker Compose

Для локального запуска без Docker дополнительно понадобятся:

- Python 3.12 или новее
- uv
- PostgreSQL

## Настройка переменных окружения

Клонируйте репозиторий:

```bash
git clone https://github.com/Artur-bit896/task-tracker-api.git
cd task-tracker-api
```

Создайте файл `.env` на основе `.env.example`.

Для Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Для Linux и macOS:

```bash
cp .env.example .env
```

Пример содержимого `.env`:

```env
DB_HOST=db
DB_PORT=5432
DB_NAME=task_tracker
DB_USER=postgres
DB_PASSWORD=change_me
```

Перед использованием измените пароль на собственный.

Файл `.env` не следует публиковать в GitHub.

## Запуск через Docker Compose

Соберите и запустите контейнеры:

```bash
docker compose up --build -d
```

Docker Compose запускает два сервиса:

- `app` — FastAPI-приложение.
- `db` — PostgreSQL.

Приложение ожидает готовности базы данных благодаря `healthcheck` и `depends_on`.

После запуска примените миграции:

```bash
docker compose exec app uv run --no-sync alembic upgrade head
```

API будет доступно по адресу:

http://localhost:8000

Интерактивная документация API:

http://localhost:8000/docs

Остановка контейнеров:

```bash
docker compose down
```

Для удаления контейнеров вместе с данными PostgreSQL:

```bash
docker compose down -v
```

**Внимание:** команда `docker compose down -v` удаляет данные базы данных, хранящиеся в Docker volume.

## Миграции базы данных

Для применения существующих миграций:

```bash
uv run alembic upgrade head
```

Для создания новой миграции:

```bash
uv run alembic revision --autogenerate -m "описание изменений"
```

Перед созданием миграций убедитесь, что приложение подключается к нужной базе данных.

## API-эндпоинты

| Метод | Эндпоинт | Описание |
|---|---|---|
| POST | `/api/v1/tasks` | Создание задачи |
| GET | `/api/v1/tasks` | Получение списка задач |
| GET | `/api/v1/tasks/{task_id}` | Получение задачи по ID |
| PATCH | `/api/v1/tasks/{task_id}` | Обновление задачи |
| DELETE | `/api/v1/tasks/{task_id}` | Удаление задачи |

Доступные статусы задач:

- `todo` — ожидает выполнения.
- `in_progress` — выполняется.
- `done` — завершена.

Пример фильтрации:

```http
GET /api/v1/tasks?status=todo
```

## Запуск тестов

Для тестирования используется отдельная база данных:

```text
task_tracker_test
```

Перед запуском тестов:

1. Запустите PostgreSQL.
2. Создайте базу данных `task_tracker_test`.
3. Убедитесь, что переменные подключения в `.env` указывают на доступный PostgreSQL.

Установите зависимости, включая инструменты разработки:

```bash
uv sync --frozen --all-groups
```

Запустите тесты:

```bash
uv run python -m pytest -v
```

Тесты самостоятельно создают и удаляют таблицы внутри `task_tracker_test`.

**Важно:** не направляйте тесты на основную базу данных `task_tracker`, поскольку тестовая конфигурация удаляет и пересоздаёт таблицы.

## Проверка качества кода

В проекте используются следующие инструменты:

Проверка форматирования:

```bash
uv run black --check .
```

Проверка импортов:

```bash
uv run isort --check-only .
```

Проверка ошибок и потенциальных проблем:

```bash
uv run ruff check .
```

Проверка типов:

```bash
uv run mypy app
```
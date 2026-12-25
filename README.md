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

Для запуска проекта через Docker:

- Git
- Docker Desktop с поддержкой Docker Compose

Для локального запуска без Docker дополнительно понадобятся:

- Python 3.12 или новее
- uv
- PostgreSQL

## Установка и настройка

Клонируйте репозиторий:

```bash
git clone https://github.com/Artur-bit896/task-tracker-api.git
cd task-tracker-api
```

Установите зависимости:

```bash
uv sync --frozen --all-groups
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

Перед запуском измените пароль на собственный.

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

## Локальный запуск без Docker

Для локального запуска необходимо иметь установленный и запущенный PostgreSQL.

Создайте основную базу данных:

```sql
CREATE DATABASE task_tracker;
```

В файле `.env` укажите параметры подключения к локальному PostgreSQL:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=task_tracker
DB_USER=postgres
DB_PASSWORD=your_password
```

Примените миграции:

```bash
uv run alembic upgrade head
```

Запустите приложение:

```bash
uv run uvicorn app.main:app --reload
```

API будет доступно по адресу:

http://localhost:8000

Документация:

http://localhost:8000/docs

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

Тесты используют параметры подключения из `.env`, но имя тестовой базы данных `task_tracker_test` задаётся непосредственно в `tests/conftest.py`.

**Важно:** тестовая конфигурация удаляет и пересоздаёт таблицы. Никогда не направляйте тесты на основную базу данных.

### Подготовка тестовой базы

Сначала запустите PostgreSQL.

Создайте отдельную базу данных:

```sql
CREATE DATABASE task_tracker_test;
```

Если PostgreSQL запущен локально, используйте в `.env`:

```env
DB_HOST=localhost
DB_PORT=5432
```

Если PostgreSQL запущен через Docker Compose и тесты запускаются на компьютере, используйте порт, опубликованный на хосте в `compose.yaml` (в текущей конфигурации — `5433`).

Установите зависимости, включая инструменты разработки:

```bash
uv sync --frozen --all-groups
```

Запустите тесты:

```bash
uv run pytest -v
```

Тесты самостоятельно создают и удаляют таблицы внутри `task_tracker_test`.

## Проверка качества кода

В проекте используются следующие инструменты.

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
# Storage Manager API

FastAPI backend для системы управления складами с MySQL базой данных.

## Архитектура

- **FastAPI** - веб-фреймворк
- **SQLAlchemy** - ORM для работы с базой данных
- **Pydantic** - валидация и сериализация данных
- **MySQL** - база данных
- **Alembic** - миграции БД

## Структура проекта

```
app/
├── api/v1/              # API роутеры
│   ├── endpoints/       # Эндпоинты для каждой сущности
│   └── api.py          # Главный роутер
├── models/             # SQLAlchemy модели
├── schemas/            # Pydantic схемы
├── repositories/       # Репозитории для работы с БД
├── config.py          # Конфигурация
├── database.py        # Подключение к БД
└── main.py           # Главный файл приложения
```

## Установка и запуск

### 1. Подготовка окружения

```bash
# Убедитесь что MySQL запущен и создана база mydb
# Скопируйте .env.example в .env и настройте подключение к БД
cp .env.example .env
```

### 2. Выполните SQL скрипт для создания таблиц

В MySQL Workbench или через CLI:
```bash
mysql -u root -p < database/database_script.sql
```

### 3. Запуск сервера

```bash
# Используя встроенную команду (рекомендуется для разработки)
python -m app.main

# Или напрямую через uvicorn
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Сервер будет доступен по адресу: http://localhost:8000

## API Документация

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **OpenAPI JSON**: http://localhost:8000/api/v1/openapi.json

## Основные эндпоинты

### Companies
- `GET /api/v1/companies/` - получить все компании
- `POST /api/v1/companies/` - создать компанию
- `GET /api/v1/companies/{id}` - получить компанию по ID
- `PUT /api/v1/companies/{id}` - обновить компанию
- `DELETE /api/v1/companies/{id}` - удалить компанию

### Users
- `GET /api/v1/users/` - получить всех пользователей
- `POST /api/v1/users/` - создать пользователя
- `GET /api/v1/users/{id}` - получить пользователя по ID
- `PUT /api/v1/users/{id}` - обновить пользователя
- `DELETE /api/v1/users/{id}` - удалить пользователя
- `GET /api/v1/users/company/{company_id}` - пользователи компании

### Storages
- `GET /api/v1/storages/` - получить все склады
- `POST /api/v1/storages/` - создать склад
- `GET /api/v1/storages/{id}` - получить склад по ID
- `PUT /api/v1/storages/{id}` - обновить склад
- `DELETE /api/v1/storages/{id}` - удалить склад
- `GET /api/v1/storages/company/{company_id}` - склады компании

### Items
- `GET /api/v1/items/` - получить все товары
- `POST /api/v1/items/` - создать товар
- `GET /api/v1/items/{id}` - получить товар по ID
- `PUT /api/v1/items/{id}` - обновить товар
- `DELETE /api/v1/items/{id}` - удалить товар
- `GET /api/v1/items/storage/{storage_id}` - товары склада
- `GET /api/v1/items/state/{state}` - товары по статусу

### History
- `GET /api/v1/histories/` - получить всю историю
- `POST /api/v1/histories/` - создать запись истории
- `GET /api/v1/histories/user/{user_id}` - история пользователя
- `GET /api/v1/histories/item/{item_id}` - история товара
- `GET /api/v1/histories/company/{company_id}` - история компании

## Примеры использования

### Создание компании
```bash
curl -X POST "http://localhost:8000/api/v1/companies/" \
  -H "Content-Type: application/json" \
  -d '{"name": "My Company"}'
```

### Создание пользователя
```bash
curl -X POST "http://localhost:8000/api/v1/users/" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Doe",
    "email": "john@example.com", 
    "password": "secret123",
    "role": "admin",
    "company_idcompany": 1
  }'
```

### Получение всех товаров склада
```bash
curl "http://localhost:8000/api/v1/items/storage/1"
```

## Конфигурация

Настройки приложения находятся в `app/config.py`. Основные переменные окружения:

- `DATABASE_URL` - строка подключения к MySQL
- `API_V1_STR` - префикс API (по умолчанию `/api/v1`)
- `PROJECT_NAME` - название проекта
- `BACKEND_CORS_ORIGINS` - разрешенные CORS origins

## База данных

Схема БД включает следующие таблицы:
- `company` - компании
- `user` - пользователи
- `storage` - склады
- `item` - товары
- `history` - история операций

Все связи между таблицами настроены через внешние ключи.

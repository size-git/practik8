# Каталог товаров - Product Catalog

Современный веб-каталог товаров с API на FastAPI и фронтендом в стиле Claude.

![Главная страница сайта](otchet/site.jpg)

## Технологии

- **Backend**: Python, FastAPI, SQLAlchemy, SQLite
- **Frontend**: HTML, CSS, JavaScript (Vanilla)
- **База данных**: SQLite3 с миграциями

## Структура проекта

```
├── app/
│   ├── database/
│   │   ├── database.py      # Конфигурация БД
│   │   ├── models.py        # Модели SQLAlchemy
│   │   └── products.db      # База данных (создается автоматически)
│   ├── migrations/
│   │   └── init_db.py       # Миграции и начальные данные
│   ├── static/
│   │   ├── index.html       # Главная страница
│   │   ├── style.css        # Стили
│   │   └── script.js        # JavaScript
│   └── main.py              # FastAPI приложение
├── cards_photo/             # Изображения товаров
├── requirements.txt         # Зависимости Python
└── run.py                   # Скрипт запуска
```

## Установка и запуск

1. Установите зависимости:
```bash
pip install -r requirements.txt
```

2. Запустите приложение:
```bash
python run.py
```

![Запуск приложения](otchet/run_py.jpg)

![Uvicorn сервер](otchet/uvicorn_run.jpg)

3. Откройте в браузере:
- Сайт: http://localhost:8000
- API документация (Swagger): http://localhost:8000/docs
- Альтернативная документация (ReDoc): http://localhost:8000/redoc

## API Endpoints

- `GET /products/all` - Получить все товары
- `GET /products/get/{id}` - Получить товар по ID

![Swagger документация](otchet/swagger.jpg)

## База данных

Структура БД включает две связанные таблицы:

1. **categories** - Категории товаров
   - id (Primary Key)
   - name
   - description

2. **products** - Товары
   - id (Primary Key)
   - name
   - description
   - price
   - image_path
   - category_id (Foreign Key → categories.id)

![Структура базы данных](otchet/database.jpg)

![Подключение к БД](otchet/db_connection.jpg)

![Таблицы в SQLite Viewer](otchet/database_tables_sqlite_viewer.jpg)

Для просмотра БД используйте:
- SQLite Viewer
- Расширение "SQLite" для VS Code
- DB Browser for SQLite

## Особенности дизайна

- Плавные анимации и переходы
- Адаптивная сетка карточек товаров
- Модальные окна с деталями товара
- Современная типографика и цветовая схема

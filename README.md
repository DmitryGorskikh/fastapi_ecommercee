# FastAPI E-Commerce API

Production-ready REST API интернет-магазина на FastAPI с async SQLAlchemy, JWT аутентификацией и PostgreSQL.

---

## Tech Stack

- **Python 3.12**
- **FastAPI** — веб-фреймворк
- **SQLAlchemy 2.0** — async ORM
- **PostgreSQL** — база данных
- **Alembic** — миграции
- **Pydantic v2** — валидация данных
- **JWT** — аутентификация (access + refresh tokens)
- **passlib + bcrypt** — хеширование паролей

---

## Архитектура

Проект построен по принципу разделения ответственности:

```
Router → Service → Repository → Database
```

- **Router** — HTTP эндпоинты, валидация схем
- **Service** — бизнес-логика, проверки, исключения
- **Repository** — запросы к БД, CRUD операции
- **Database** — SQLAlchemy models, migrations

---

## Структура проекта

```
app/
├── api/
│   ├── router.py
│   └── v1/
│       ├── auth.py
│       ├── categories.py
│       ├── products.py
│       ├── reviews.py
│       ├── cart.py
│       ├── orders.py
│       └── wishlist.py
├── core/
│   ├── auth.py           # JWT утилиты
│   ├── config.py         # pydantic-settings
│   └── dependencies.py   # FastAPI dependencies
├── db/
│   ├── base.py           # DeclarativeBase + TimestampMixin
│   └── session.py        # async engine + sessionmaker
├── models/
│   ├── user.py
│   ├── category.py
│   ├── product.py
│   ├── review.py
│   ├── cart.py
│   ├── order.py
│   └── wishlist.py
├── repositories/
│   ├── base.py           # BaseRepository + ActiveMixin
│   ├── user.py
│   ├── category.py
│   ├── product.py
│   ├── review.py
│   ├── cart.py
│   ├── order.py
│   └── wishlist.py
├── schemas/
│   ├── user.py
│   ├── category.py
│   ├── product.py
│   ├── review.py
│   ├── cart.py
│   ├── order.py
│   └── wishlist.py
├── services/
│   ├── auth.py
│   ├── category.py
│   ├── product.py
│   ├── review.py
│   ├── cart.py
│   ├── order.py
│   └── wishlist.py
└── main.py
```

---

## Установка и запуск

### 1. Клонировать репозиторий

```bash
git clone https://github.com/your-username/fastapi_ecommerce.git
cd fastapi_ecommerce
```

### 2. Создать виртуальное окружение

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```

### 3. Установить зависимости

```bash
pip install -r requirements.txt
```

### 4. Настроить переменные окружения

```bash
cp .env.example .env
```

Заполни `.env`:

```bash
DEBUG=True

DB_HOST=localhost
DB_PORT=5432
DB_USER=your_db_user
DB_PASS=your_db_password
DB_NAME=your_db_name

# Генерация: openssl rand -hex 32
SECRET_KEY=your-secret-key
```

### 5. Применить миграции

```bash
alembic upgrade head
```

### 6. Запустить сервер

```bash
fastapi dev app/main.py
```

Документация доступна по адресу: `http://127.0.0.1:8000/docs`

---

## API Endpoints

### Auth
| Метод | Путь | Описание |
|-------|------|----------|
| POST | `/api/v1/auth/register` | Регистрация |
| POST | `/api/v1/auth/login` | Вход |
| POST | `/api/v1/auth/refresh` | Обновление токена |

### Categories
| Метод | Путь | Описание | Доступ |
|-------|------|----------|--------|
| GET | `/api/v1/categories/` | Список категорий | Публичный |
| GET | `/api/v1/categories/{id}` | Категория по ID | Публичный |
| POST | `/api/v1/categories/` | Создать категорию | Auth |
| PUT | `/api/v1/categories/{id}` | Обновить категорию | Auth |
| DELETE | `/api/v1/categories/{id}` | Удалить категорию | Auth |

### Products
| Метод | Путь | Описание | Доступ |
|-------|------|----------|--------|
| GET | `/api/v1/products/` | Список товаров | Публичный |
| GET | `/api/v1/products/{id}` | Товар по ID | Публичный |
| GET | `/api/v1/products/slug/{slug}` | Товар по slug | Публичный |
| GET | `/api/v1/products/category/{id}` | Товары по категории | Публичный |
| POST | `/api/v1/products/` | Создать товар | Seller |
| PUT | `/api/v1/products/{id}` | Обновить товар | Seller |
| DELETE | `/api/v1/products/{id}` | Удалить товар | Seller |

### Reviews
| Метод | Путь | Описание | Доступ |
|-------|------|----------|--------|
| GET | `/api/v1/reviews/product/{id}` | Отзывы на товар | Публичный |
| GET | `/api/v1/reviews/user/{id}` | Отзывы пользователя | Публичный |
| POST | `/api/v1/reviews/` | Оставить отзыв | Buyer |
| DELETE | `/api/v1/reviews/{id}` | Удалить отзыв | Auth |

### Cart
| Метод | Путь | Описание | Доступ |
|-------|------|----------|--------|
| GET | `/api/v1/cart/` | Корзина | Auth |
| POST | `/api/v1/cart/items` | Добавить товар | Auth |
| PUT | `/api/v1/cart/items/{id}` | Обновить количество | Auth |
| DELETE | `/api/v1/cart/items/{id}` | Удалить товар | Auth |
| DELETE | `/api/v1/cart/` | Очистить корзину | Auth |

### Orders
| Метод | Путь | Описание | Доступ |
|-------|------|----------|--------|
| GET | `/api/v1/orders/` | Мои заказы | Auth |
| GET | `/api/v1/orders/{id}` | Заказ по ID | Auth |
| POST | `/api/v1/orders/` | Создать заказ из корзины | Auth |
| POST | `/api/v1/orders/{id}/cancel` | Отменить заказ | Auth |

### Wishlist
| Метод | Путь | Описание | Доступ |
|-------|------|----------|--------|
| GET | `/api/v1/wishlist/` | Список желаний | Auth |
| POST | `/api/v1/wishlist/{product_id}` | Добавить товар | Auth |
| DELETE | `/api/v1/wishlist/{product_id}` | Удалить товар | Auth |

---

## Модели данных

### User
- Роли: `buyer`, `seller`, `admin`
- JWT аутентификация (access 30 мин, refresh 7 дней)

### Product
- Привязан к категории и продавцу
- Поддержка slug для SEO
- Автоматический пересчёт рейтинга при добавлении отзыва
- Проверка остатков на складе при заказе

### Order
- Статусы: `pending` → `paid` → `shipped` → `delivered` / `cancelled`
- Создаётся из корзины одним запросом
- Сохраняет цену товара на момент покупки (`unit_price`)

---

## Особенности реализации

- **Unit of Work** — `commit` происходит в FastAPI dependency, не в роутерах
- **Soft delete** — товары и категории помечаются `is_active=False`
- **Составные индексы** — оптимизированы запросы по `category_id + is_active`
- **Stock validation** — проверка остатков при добавлении в корзину и при оформлении заказа
- **selectinload** — явная загрузка relationships, без N+1 проблем

---

## Требования

- Python 3.12+
- PostgreSQL 14+
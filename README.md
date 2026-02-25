# 1. Установка

cd news
uv init --python 3.12
uv add django

# 2. Настройка окружения
Создайте файл .env в корне проекта:

DJANGO_SECRET_KEY=какой‑нибудь_секрет
DJANGO_DEBUG=1
DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost
# 3. Миграции
bash
uv run python manage.py makemigrations
uv run python manage.py migrate
uv run python manage.py createsuperuser
Запуск
bash
uv run python manage.py runserver
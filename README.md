### Используемые библиотеки и фреймворки: 
- Django REST Framework
- request
- poetry

### Запуск
1. Установить poetry:
```angular2html
pip install poetry
```
2. Установить зависимости:
```angular2html
poetry init
poetry install
```
3. Применить миграции:
```angular2html
python manage.py migrate
```
4. Запустить сервис:
```angular2html
python manage.py runserver
```
5. Перейти по urls: http://127.0.0.1:8000/api/v1/phone_number/

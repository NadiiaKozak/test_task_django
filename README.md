Test task django 
---------------------

[git](https://github.com/NadiiaKozak/test_task_django)


## Залежності:

- Python 3.9+
- PostgresQL 14
- Django
-----------

## Встановлення
git clone https://github.com/NadiiaKozak/test_task_django 

cd test_task_django

python -m venv venv

source venv/bin/activate

pip install -r requirements.txt

-----------
## Застосувати міграції:

python manage.py migrate

-----------
## Сурперкористувач:

login: Admin
psw: 123
-----------
## Запуск

python manage.py runserver

-----------
## Тести

python manage.py test app

-----------
## API
Створити бронювання

POST /booking/

## Приклад успішного запиту
curl -X POST http://127.0.0.1:8000/ \
  -H "Content-Type: application/json" \
  -d '{
    "table": 1,
    "date": "20.05.2026T14:00",
    "client_name": "John Doe",
    "client_phone": "+380000000000"
  }'
# Столик не існує

curl -X POST http://127.0.0.1:8000/ \
  -H "Content-Type: application/json" \
  -d '{
    "table": 999,
    "date": "20.05.2026T18:00",
    "client_name": "John Doe",
    "client_phone": "+380000000000"
  }'

# Столик вже зайнятий на цей час
# перше бронювання (успішне)
curl -X POST http://127.0.0.1:8000/ \
  -H "Content-Type: application/json" \
  -d '{
    "table": 1,
    "date": "20.05.2026T18:00",
    "client_name": "Alice",
    "client_phone": "+380000000001"
  }'

# повторне бронювання на той самий час
curl -X POST http://127.0.0.1:8000/ \
  -H "Content-Type: application/json" \
  -d '{
    "table": 1,
    "date": "20.05.2026T18:00",
    "client_name": "Bob",
    "client_phone": "+380000000002"
  }'

# Невалідна дата 
curl -X POST http://127.0.0.1:8000/ \
  -H "Content-Type: application/json" \
  -d '{
    "table": 1,
    "date": "wrong-date-format",
    "client_name": "John Doe",
    "client_phone": "+380000000000"
  }'
# відсутнє поле 
curl -X POST http://127.0.0.1:8000/ \
  -H "Content-Type: application/json" \
  -d '{
    "table": 1,
    "date": "20.05.2026T18:00",
    "client_name": "John Doe"
  }'

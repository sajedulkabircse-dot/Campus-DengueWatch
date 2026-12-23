# Campus DengueWatch

## Run
    pip install -r requirements.txt
    python manage.py migrate
    python manage.py seed_demo
    python manage.py runserver
Open http://127.0.0.1:8000

## Demo accounts (password: Demo@12345)
- admin@demo.com (Admin)
- team@demo.com (Spray team)
- user@demo.com (Student)

## Flow
Guest views map -> user logs in, pins a location and uploads a photo -> admin assigns a spray team
-> team sprays and uploads an after photo -> admin checks and deletes the report.

# Student Management API (Django + DRF)

## Setup
1. Install dependencies:
   - `pip install django==6.0 djangorestframework dataclasses-json psycopg2-binary`
2. Configure database (defaults shown):
   - `POSTGRES_DB=student_management_db`
   - `POSTGRES_USER=postgres`
   - `POSTGRES_PASSWORD=postgres`
   - `POSTGRES_HOST=localhost`
   - `POSTGRES_PORT=5432`
   - If `psycopg2-binary` is missing, the project falls back to SQLite automatically.
3. Run migrations:
   - `python manage.py makemigrations`
   - `python manage.py migrate`
4. Create a superuser (optional): `python manage.py createsuperuser`
5. Start the server: `python manage.py runserver`

## Sample data (from Django shell)
```python
from students.models import Course, Student
python_course = Course.objects.create(course_name='Python Basics', duration='6 weeks')
django_course = Course.objects.create(course_name='Django Web', duration='8 weeks')
Student.objects.create(name='Ada Lovelace', email='ada@example.com', age=20, course=python_course)
Student.objects.create(name='Alan Turing', email='alan@example.com', age=22, course=django_course)
```

## API endpoints
- `POST /api/students/` create
- `GET /api/students/` list
- `GET /api/students/<id>/` retrieve
- `PUT /api/students/<id>/` update
- `DELETE /api/students/<id>/` delete

## Frontend
- `/` list students (uses API internally)
- `/add/` add student form (uses API internally)

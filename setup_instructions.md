# ============================================================
# Student Management System — Setup Instructions
# ============================================================
# Step-by-step guide to get the project running locally.
# ============================================================


## Prerequisites

Make sure you have the following installed:

1. **Python 3.10+** — [Download](https://www.python.org/downloads/)
2. **MySQL 8.0+** — [Download](https://dev.mysql.com/downloads/)
3. **pip** (comes with Python)


## Step 1: Create the MySQL Database

Open MySQL command line or MySQL Workbench and run:

```sql
CREATE DATABASE student_management_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

> If you use a different database name, username, or password, update the `.env` file accordingly.


## Step 2: Configure Environment Variables

Edit the `.env` file in the project root with your MySQL credentials:

```
DB_NAME=student_management_db
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_HOST=localhost
DB_PORT=3306
```


## Step 3: Create a Python Virtual Environment

```bash
# Navigate to the project directory
cd "d:\Projects\Student Management"

# Create virtual environment
python -m venv venv

# Activate it (Windows)
venv\Scripts\activate

# Activate it (Mac/Linux)
# source venv/bin/activate
```


## Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

> **Note**: If `mysqlclient` fails to install on Windows, you may need to install
> Visual C++ Build Tools or use a pre-built wheel:
> ```bash
> pip install mysqlclient
> ```
> Alternatively, you can download a `.whl` file from
> https://www.lfd.uci.edu/~gohlke/pythonlibs/#mysqlclient


## Step 5: Run Django Migrations

```bash
cd django_app

# Create migration files from models
python manage.py makemigrations students

# Apply migrations to create database tables
python manage.py migrate

# Create a superuser for the admin panel
python manage.py createsuperuser
```

When prompted, enter your desired admin username, email, and password.


## Step 6: Load Sample Data (Optional)

After migrations, load the test data:

```bash
cd ..
mysql -u root -p student_management_db < sample_data.sql
```

Or copy-paste the SQL from `sample_data.sql` into MySQL Workbench.


## Step 7: Start the Django Server

```bash
cd django_app
python manage.py runserver
```

Django will start on **http://localhost:8000**

- **Home Page**: http://localhost:8000/
- **Admin Panel**: http://localhost:8000/admin/
- **Login**: http://localhost:8000/login/
- **Register**: http://localhost:8000/register/


## Step 8: Start the FastAPI Server

Open a **new terminal**, activate the venv, and run:

```bash
cd "d:\Projects\Student Management"
venv\Scripts\activate

# Start FastAPI on port 8001
uvicorn fastapi_service.main:app --port 8001 --reload
```

FastAPI will start on **http://localhost:8001**

- **Swagger Docs**: http://localhost:8001/docs
- **ReDoc Docs**: http://localhost:8001/redoc
- **All Students**: http://localhost:8001/students


## API Endpoints Quick Reference

| Method   | Endpoint                       | Description               |
|----------|--------------------------------|---------------------------|
| `GET`    | `/students`                    | List all students         |
| `POST`   | `/students`                    | Add a new student         |
| `GET`    | `/students/{id}`               | Get student details       |
| `PUT`    | `/students/{id}`               | Update a student          |
| `DELETE` | `/students/{id}`               | Delete a student          |
| `GET`    | `/students/{id}/marks`         | Get student marks         |
| `GET`    | `/students/{id}/attendance`    | Get student attendance    |

### Query Parameters

- `skip` — Pagination offset (default: 0)
- `limit` — Records per page (default: 10, max: 100)
- `course_id` — Filter students by course

### Example API Calls

```bash
# List first 5 students
curl http://localhost:8001/students?limit=5

# Get student with ID 1
curl http://localhost:8001/students/1

# Filter by course ID 1 (Computer Science)
curl http://localhost:8001/students?course_id=1

# Add a new student
curl -X POST http://localhost:8001/students \
  -H "Content-Type: application/json" \
  -d '{"name": "Test Student", "email": "test@email.com", "course_id": 1}'

# Get marks for student 1
curl http://localhost:8001/students/1/marks

# Get attendance for student 1
curl http://localhost:8001/students/1/attendance
```


## Troubleshooting

### "Can't connect to MySQL server"
- Make sure MySQL service is running
- Check the `.env` credentials match your MySQL setup

### "mysqlclient" installation fails
- Try installing `pymysql` as an alternative:
  ```bash
  pip install pymysql
  ```
  Then add to `django_app/student_management/__init__.py`:
  ```python
  import pymysql
  pymysql.install_as_MySQLdb()
  ```

### "No module named 'students'"
- Make sure you're running Django commands from inside the `django_app/` directory

### Port already in use
- Use a different port: `python manage.py runserver 8080`
- Or for FastAPI: `uvicorn fastapi_service.main:app --port 8002`

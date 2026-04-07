# TrackMyClass — Student Management System

A professional backend system built with **Django** and **FastAPI**, sharing a common **MySQL** database.

> Django handles authentication & admin panel | FastAPI powers the REST API layer

---

## 🏗️ Architecture

```
┌──────────────────────────┐     ┌──────────────────────────┐
│      Django (:8000)      │     │     FastAPI (:8001)      │
│                          │     │                          │
│  • User Authentication   │     │  • REST API (CRUD)       │
│  • Admin Panel (CRUD)    │     │  • Swagger / ReDoc Docs  │
│  • Session Management    │     │  • Pagination & Filters  │
│  • Template Rendering    │     │  • Request Logging       │
│                          │     │                          │
└───────────┬──────────────┘     └───────────┬──────────────┘
            │                                │
            └──────────┬─────────────────────┘
                       │
              ┌────────▼────────┐
              │   MySQL (3306)  │
              │                 │
              │  • courses      │
              │  • students     │
              │  • marks        │
              │  • attendance   │
              └─────────────────┘
```

## ✨ Features

### Django Application
- 🔐 User authentication (login, logout, registration)
- 🛠️ Admin panel with search, filters, and date hierarchy
- 📊 Dashboard with live statistics
- 🎨 Clean, responsive UI templates

### FastAPI Service
- 📡 RESTful API with full CRUD operations
- 📄 Auto-generated Swagger & ReDoc documentation
- 📑 Pagination with `skip` / `limit` parameters
- 🔍 Filtering (students by course) and search
- 🩺 Health check endpoint (`/health`)
- 📝 Request/response logging middleware
- ⚠️ Structured error handling with proper HTTP codes
- ✅ Pydantic v2 validation with type safety

### Database & DevOps
- 🗄️ MySQL with indexed columns for fast queries
- 🔒 Environment-based configuration (`.env`)
- 📋 Sample data script for quick testing

---

## 🛠️ Tech Stack

| Layer          | Technology               |
|----------------|--------------------------|
| Auth & Admin   | Django 5.x               |
| REST API       | FastAPI + Uvicorn         |
| ORM (Django)   | Django ORM               |
| ORM (FastAPI)  | SQLAlchemy 2.x           |
| Validation     | Pydantic v2              |
| Database       | MySQL 8.x                |
| DB Driver      | mysqlclient + PyMySQL    |

---

## 📁 Project Structure

```
TrackMyClass/
├── django_app/
│   ├── manage.py
│   ├── student_management/        # Django project config
│   │   ├── settings.py            # MySQL, auth, middleware config
│   │   ├── urls.py                # Root URL routing
│   │   ├── wsgi.py
│   │   └── asgi.py
│   └── students/                  # Django app
│       ├── models.py              # Course, Student, Marks, Attendance
│       ├── admin.py               # Admin panel customization
│       ├── views.py               # Auth views + dashboard
│       ├── forms.py               # Registration form
│       ├── urls.py                # App URL routing
│       └── templates/students/    # HTML templates
│
├── fastapi_service/
│   ├── main.py                    # App entry, middleware, CORS
│   ├── database.py                # SQLAlchemy engine & session
│   ├── models.py                  # SQLAlchemy models (mirrors Django)
│   ├── schemas.py                 # Pydantic request/response schemas
│   └── routers/
│       └── students.py            # All student API endpoints
│
├── .env                           # Environment variables
├── .gitignore
├── requirements.txt
├── sample_data.sql
└── README.md
```

---

## 🚀 Quick Start

### Prerequisites
- Python 3.10+
- MySQL 8.0+

### 1. Clone & Setup

```bash
git clone <repository-url>
cd TrackMyClass

# Create virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS/Linux

# Install dependencies
pip install -r requirements.txt
```

### 2. Configure Database

```bash
# Create MySQL database
mysql -u root -e "CREATE DATABASE IF NOT EXISTS student_management_db CHARACTER SET utf8mb4;"

# Update .env with your MySQL credentials
```

### 3. Run Django

```bash
cd django_app
python manage.py makemigrations students
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

### 4. Run FastAPI (new terminal)

```bash
uvicorn fastapi_service.main:app --port 8001 --reload
```

### 5. Load Sample Data (optional)

```bash
mysql -u root student_management_db < sample_data.sql
```

---

## 📡 API Endpoints

| Method   | Endpoint                       | Description                  |
|----------|--------------------------------|------------------------------|
| `GET`    | `/health`                      | Health check + DB status     |
| `GET`    | `/api/v1/students`             | List students (paginated)    |
| `POST`   | `/api/v1/students`             | Create a new student         |
| `GET`    | `/api/v1/students/{id}`        | Get student details          |
| `PUT`    | `/api/v1/students/{id}`        | Update student               |
| `DELETE` | `/api/v1/students/{id}`        | Delete student               |
| `GET`    | `/api/v1/students/{id}/marks`  | Get student's marks          |
| `GET`    | `/api/v1/students/{id}/attendance` | Get attendance records   |

### Query Parameters

| Parameter   | Type   | Default | Description                  |
|-------------|--------|---------|------------------------------|
| `skip`      | int    | 0       | Pagination offset            |
| `limit`     | int    | 10      | Records per page (max 100)   |
| `course_id` | int    | —       | Filter by course             |
| `search`    | string | —       | Search by name or email      |

### Example Requests

```bash
# List students with pagination
curl "http://localhost:8001/api/v1/students?skip=0&limit=5"

# Filter by course
curl "http://localhost:8001/api/v1/students?course_id=1"

# Search students
curl "http://localhost:8001/api/v1/students?search=rahul"

# Create student
curl -X POST "http://localhost:8001/api/v1/students" \
  -H "Content-Type: application/json" \
  -d '{"name": "John Doe", "email": "john@email.com", "course_id": 1}'

# Get marks
curl "http://localhost:8001/api/v1/students/1/marks"
```

---

## 🖥️ Django URLs

| URL             | Description                |
|-----------------|----------------------------|
| `/`             | Home dashboard             |
| `/login/`       | User login                 |
| `/register/`    | User registration          |
| `/logout/`      | Logout                     |
| `/admin/`       | Django admin panel         |

---

## 📄 API Documentation

Once FastAPI is running, visit:
- **Swagger UI**: http://localhost:8001/docs
- **ReDoc**: http://localhost:8001/redoc

---

## 📜 License

This project is for educational purposes.

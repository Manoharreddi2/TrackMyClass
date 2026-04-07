# ==============================================
# FastAPI Service - Database Connection
# ==============================================
# Configures SQLAlchemy to connect to the same
# MySQL database used by Django.
# Uses PyMySQL as the MySQL driver.
# ==============================================

import os
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv

# Load environment variables from the project root .env file
load_dotenv(os.path.join(os.path.dirname(os.path.dirname(__file__)), '.env'))

# ---- Read DB credentials from environment ----
DB_NAME = os.getenv('DB_NAME', 'student_management_db')
DB_USER = os.getenv('DB_USER', 'root')
DB_PASSWORD = os.getenv('DB_PASSWORD', 'password')
DB_HOST = os.getenv('DB_HOST', 'localhost')
DB_PORT = os.getenv('DB_PORT', '3306')

# ---- Build the database URL ----
# Format: mysql+pymysql://user:password@host:port/database
# Handle empty password case
if DB_PASSWORD:
    DATABASE_URL = f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
else:
    DATABASE_URL = f"mysql+pymysql://{DB_USER}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

# ---- Create SQLAlchemy Engine ----
# pool_pre_ping: Tests connections before using them (handles stale connections)
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    echo=False  # Set to True to see SQL queries in console (for debugging)
)

# ---- Session Factory ----
# Each request gets its own session, closed after use
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# ---- Base Class for Models ----
Base = declarative_base()


def get_db():
    """
    Dependency function for FastAPI.
    Creates a new database session for each request
    and closes it when the request is done.

    Usage in routes:
        @router.get("/example")
        def example(db: Session = Depends(get_db)):
            ...
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

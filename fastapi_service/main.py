# ==============================================
# FastAPI Service - Main Application Entry Point
# ==============================================
# Run with: uvicorn fastapi_service.main:app --port 8001 --reload
#
# Features:
# - REST API with versioned endpoints (/api/v1/)
# - Auto-generated Swagger docs at /docs
# - Request/response logging middleware
# - Health check endpoint
# - CORS middleware
# ==============================================

import time
import logging
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request

from .routers import students

# ---- Configure Logging ----
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)-7s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
logger = logging.getLogger("trackmyclass")


# ==============================================
# Request Logging Middleware
# ==============================================
class RequestLoggingMiddleware(BaseHTTPMiddleware):
    """
    Logs every incoming request with:
    - HTTP method and path
    - Response status code
    - Processing time in milliseconds
    """
    async def dispatch(self, request: Request, call_next):
        start_time = time.perf_counter()

        # Process the request
        response = await call_next(request)

        # Calculate processing time
        duration_ms = (time.perf_counter() - start_time) * 1000

        # Log the request details
        logger.info(
            "%s %s → %d (%.1fms)",
            request.method,
            request.url.path,
            response.status_code,
            duration_ms,
        )

        # Add processing time header to response
        response.headers["X-Process-Time-Ms"] = f"{duration_ms:.1f}"
        return response


# ---- Create the FastAPI Application ----
app = FastAPI(
    title="TrackMyClass API",
    description="""
    ## TrackMyClass — REST API

    A professional REST API for managing students, marks, and attendance records.

    ### Features
    - **CRUD Operations** — Create, Read, Update, Delete students
    - **Marks Management** — View subject-wise marks per student
    - **Attendance Tracking** — View daily attendance records
    - **Pagination** — Skip/limit based pagination on list endpoints
    - **Filtering** — Filter students by course
    - **Search** — Search students by name or email
    - **Health Check** — Monitor API and database health

    ### Architecture
    This API runs alongside a Django admin panel. Both services share
    the same MySQL database — Django manages auth & admin, FastAPI
    powers the API layer.
    """,
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)


# ---- Register Middleware ----
app.add_middleware(RequestLoggingMiddleware)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ---- Include Routers (API v1) ----
app.include_router(students.router, prefix="/api/v1")


# ---- Root Endpoint ----
@app.get("/", tags=["Root"], summary="API Information")
def root():
    """Root endpoint — returns basic API information."""
    return {
        "application": "TrackMyClass API",
        "version": "1.0.0",
        "documentation": "/docs",
        "endpoints": {
            "health": "/health",
            "students": "/api/v1/students",
            "student_detail": "/api/v1/students/{id}",
            "student_marks": "/api/v1/students/{id}/marks",
            "student_attendance": "/api/v1/students/{id}/attendance",
        },
    }


# ---- Health Check Endpoint ----
@app.get("/health", tags=["Health"], summary="Health Check")
def health_check():
    """
    Returns the health status of the API and database connection.
    Useful for monitoring and container orchestration.
    """
    from .database import engine

    db_status = "healthy"
    try:
        # Test database connectivity
        with engine.connect() as conn:
            conn.execute(engine.raw_connection().cursor().execute("SELECT 1") or conn.exec_driver_sql("SELECT 1"))
        db_status = "healthy"
    except Exception as e:
        db_status = f"unhealthy: {str(e)}"

    return {
        "status": "running",
        "database": db_status,
        "version": "1.0.0",
    }

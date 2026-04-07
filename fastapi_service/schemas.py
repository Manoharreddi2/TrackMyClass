# ==============================================
# FastAPI Service - Pydantic Schemas
# ==============================================
# Defines request/response schemas for API
# validation using Pydantic v2.
#
# Schema naming convention:
# - *Base    → shared fields
# - *Create  → fields required when creating
# - *Update  → fields for updating (all optional)
# - *Response → fields returned in API responses
# ==============================================

from pydantic import BaseModel, EmailStr, Field
from datetime import date
from decimal import Decimal
from typing import Optional, List


# ==============================================
# Course Schemas
# ==============================================

class CourseBase(BaseModel):
    """Base schema with shared course fields."""
    course_name: str = Field(..., min_length=1, max_length=200, description="Name of the course")


class CourseResponse(CourseBase):
    """Schema for course data in API responses."""
    id: int

    class Config:
        from_attributes = True  # Allows reading data from SQLAlchemy models


# ==============================================
# Student Schemas
# ==============================================

class StudentBase(BaseModel):
    """Base schema with shared student fields."""
    name: str = Field(..., min_length=1, max_length=200, description="Student's full name")
    email: EmailStr = Field(..., description="Student's email address")
    course_id: int = Field(..., gt=0, description="ID of the course the student is enrolled in")


class StudentCreate(StudentBase):
    """Schema for creating a new student (same as base)."""
    pass


class StudentUpdate(BaseModel):
    """Schema for updating a student (all fields optional)."""
    name: Optional[str] = Field(None, min_length=1, max_length=200)
    email: Optional[EmailStr] = None
    course_id: Optional[int] = Field(None, gt=0)


class StudentResponse(StudentBase):
    """Schema for student data in API responses."""
    id: int
    course: CourseResponse  # Include full course details

    class Config:
        from_attributes = True


class StudentListResponse(BaseModel):
    """Schema for student data in list responses (simplified)."""
    id: int
    name: str
    email: str
    course_id: int
    course_name: str  # Just the name, not full course object

    class Config:
        from_attributes = True


# ==============================================
# Marks Schemas
# ==============================================

class MarksBase(BaseModel):
    """Base schema with shared marks fields."""
    subject: str = Field(..., min_length=1, max_length=200, description="Subject name")
    marks: Decimal = Field(..., ge=0, le=100, description="Marks obtained (0-100)")


class MarksResponse(MarksBase):
    """Schema for marks data in API responses."""
    id: int
    student_id: int

    class Config:
        from_attributes = True


# ==============================================
# Attendance Schemas
# ==============================================

class AttendanceBase(BaseModel):
    """Base schema with shared attendance fields."""
    date: date = Field(..., description="Date of attendance")
    status: str = Field(..., pattern="^(Present|Absent)$", description="Present or Absent")


class AttendanceResponse(AttendanceBase):
    """Schema for attendance data in API responses."""
    id: int
    student_id: int

    class Config:
        from_attributes = True


# ==============================================
# Paginated Response Schema
# ==============================================

class PaginatedStudentResponse(BaseModel):
    """Wrapper for paginated student list responses."""
    total: int = Field(..., description="Total number of students")
    skip: int = Field(..., description="Number of records skipped")
    limit: int = Field(..., description="Maximum records per page")
    students: List[StudentListResponse]

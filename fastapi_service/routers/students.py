# ==============================================
# FastAPI Service - Student API Routes
# ==============================================
# All student-related API endpoints:
# - CRUD operations for students
# - Get marks and attendance for a student
# - Filtering by course, search, and pagination
# ==============================================

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session, joinedload
from sqlalchemy import or_
from typing import Optional

from ..database import get_db
from ..models import Student, Course, Marks, Attendance
from ..schemas import (
    StudentCreate,
    StudentUpdate,
    StudentResponse,
    StudentListResponse,
    PaginatedStudentResponse,
    MarksResponse,
    AttendanceResponse,
)

# Create a router with a prefix and tag for Swagger docs
router = APIRouter(
    prefix="/students",
    tags=["Students"],  # Groups endpoints in Swagger UI
)


# ==============================================
# GET /students - List all students
# ==============================================
@router.get("/", response_model=PaginatedStudentResponse, summary="List all students")
def list_students(
    skip: int = Query(0, ge=0, description="Number of records to skip"),
    limit: int = Query(10, ge=1, le=100, description="Max records to return (1-100)"),
    course_id: Optional[int] = Query(None, description="Filter by course ID"),
    search: Optional[str] = Query(None, min_length=1, description="Search by name or email"),
    db: Session = Depends(get_db),
):
    """
    Retrieve a paginated list of students.

    - **skip**: Number of records to skip (for pagination)
    - **limit**: Maximum number of records to return
    - **course_id**: Optional filter — only return students in this course
    - **search**: Optional search — matches against student name or email
    """
    # Build the base query with eager loading of course
    query = db.query(Student).options(joinedload(Student.course))

    # Apply course filter if provided
    if course_id is not None:
        course = db.query(Course).filter(Course.id == course_id).first()
        if not course:
            raise HTTPException(status_code=404, detail=f"Course with ID {course_id} not found")
        query = query.filter(Student.course_id == course_id)

    # Apply search filter if provided (searches name and email)
    if search:
        search_pattern = f"%{search}%"
        query = query.filter(
            or_(
                Student.name.ilike(search_pattern),
                Student.email.ilike(search_pattern),
            )
        )

    # Get total count (before pagination)
    total = query.count()

    # Apply pagination and ordering
    students = query.order_by(Student.id).offset(skip).limit(limit).all()

    # Transform to response format
    student_list = [
        StudentListResponse(
            id=s.id,
            name=s.name,
            email=s.email,
            course_id=s.course_id,
            course_name=s.course.course_name,
        )
        for s in students
    ]

    return PaginatedStudentResponse(
        total=total,
        skip=skip,
        limit=limit,
        students=student_list,
    )


# ==============================================
# POST /students - Create a new student
# ==============================================
@router.post("/", response_model=StudentResponse, status_code=201, summary="Add a new student")
def create_student(
    student_data: StudentCreate,
    db: Session = Depends(get_db),
):
    """
    Create a new student.

    - **name**: Student's full name
    - **email**: Unique email address
    - **course_id**: ID of the course to enroll in
    """
    # Check if course exists
    course = db.query(Course).filter(Course.id == student_data.course_id).first()
    if not course:
        raise HTTPException(
            status_code=404,
            detail=f"Course with ID {student_data.course_id} not found"
        )

    # Check if email already exists
    existing = db.query(Student).filter(Student.email == student_data.email).first()
    if existing:
        raise HTTPException(
            status_code=400,
            detail=f"A student with email '{student_data.email}' already exists"
        )

    # Create and save the new student
    new_student = Student(
        name=student_data.name,
        email=student_data.email,
        course_id=student_data.course_id,
    )
    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return new_student


# ==============================================
# GET /students/{id} - Get student details
# ==============================================
@router.get("/{student_id}", response_model=StudentResponse, summary="Get student details")
def get_student(
    student_id: int,
    db: Session = Depends(get_db),
):
    """
    Retrieve detailed information about a specific student by their ID.
    Includes the full course information.
    """
    student = (
        db.query(Student)
        .options(joinedload(Student.course))
        .filter(Student.id == student_id)
        .first()
    )

    if not student:
        raise HTTPException(status_code=404, detail=f"Student with ID {student_id} not found")

    return student


# ==============================================
# PUT /students/{id} - Update student
# ==============================================
@router.put("/{student_id}", response_model=StudentResponse, summary="Update student")
def update_student(
    student_id: int,
    student_data: StudentUpdate,
    db: Session = Depends(get_db),
):
    """
    Update an existing student's information.
    Only provided fields will be updated (partial update).
    """
    # Find the student
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail=f"Student with ID {student_id} not found")

    # Update only the fields that were provided
    update_data = student_data.model_dump(exclude_unset=True)

    # Validate course_id if being updated
    if 'course_id' in update_data:
        course = db.query(Course).filter(Course.id == update_data['course_id']).first()
        if not course:
            raise HTTPException(
                status_code=404,
                detail=f"Course with ID {update_data['course_id']} not found"
            )

    # Validate email uniqueness if being updated
    if 'email' in update_data and update_data['email'] != student.email:
        existing = db.query(Student).filter(Student.email == update_data['email']).first()
        if existing:
            raise HTTPException(
                status_code=400,
                detail=f"A student with email '{update_data['email']}' already exists"
            )

    # Apply updates
    for field, value in update_data.items():
        setattr(student, field, value)

    db.commit()
    db.refresh(student)

    return student


# ==============================================
# DELETE /students/{id} - Delete student
# ==============================================
@router.delete("/{student_id}", summary="Delete student")
def delete_student(
    student_id: int,
    db: Session = Depends(get_db),
):
    """
    Delete a student and all their related records (marks, attendance).
    This operation is irreversible.
    """
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail=f"Student with ID {student_id} not found")

    student_name = student.name
    db.delete(student)
    db.commit()

    return {"message": f"Student '{student_name}' (ID: {student_id}) deleted successfully"}


# ==============================================
# GET /students/{id}/marks - Get student's marks
# ==============================================
@router.get("/{student_id}/marks", response_model=list[MarksResponse], summary="Get student marks")
def get_student_marks(
    student_id: int,
    db: Session = Depends(get_db),
):
    """
    Retrieve all subject-wise marks for a specific student.
    """
    # Verify student exists
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail=f"Student with ID {student_id} not found")

    marks = db.query(Marks).filter(Marks.student_id == student_id).order_by(Marks.subject).all()
    return marks


# ==============================================
# GET /students/{id}/attendance - Get attendance
# ==============================================
@router.get(
    "/{student_id}/attendance",
    response_model=list[AttendanceResponse],
    summary="Get student attendance",
)
def get_student_attendance(
    student_id: int,
    db: Session = Depends(get_db),
):
    """
    Retrieve all attendance records for a specific student.
    Records are ordered by date (most recent first).
    """
    # Verify student exists
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail=f"Student with ID {student_id} not found")

    attendance = (
        db.query(Attendance)
        .filter(Attendance.student_id == student_id)
        .order_by(Attendance.date.desc())
        .all()
    )

    return attendance

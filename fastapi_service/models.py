# ==============================================
# FastAPI Service - SQLAlchemy Models
# ==============================================
# These models mirror the Django models exactly.
# They map to the SAME database tables created
# by Django migrations.
#
# IMPORTANT: Table names must match Django's
# db_table settings (courses, students, marks, attendance)
# ==============================================

from sqlalchemy import Column, Integer, String, Date, DECIMAL, ForeignKey
from sqlalchemy.orm import relationship
from .database import Base


class Course(Base):
    """Mirrors Django's Course model."""
    __tablename__ = 'courses'

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    course_name = Column(String(200), unique=True, nullable=False)

    # Relationship: One course has many students
    students = relationship("Student", back_populates="course")

    def __repr__(self):
        return f"<Course(id={self.id}, name='{self.course_name}')>"


class Student(Base):
    """Mirrors Django's Student model."""
    __tablename__ = 'students'

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(200), nullable=False, index=True)
    email = Column(String(254), unique=True, nullable=False)
    course_id = Column(Integer, ForeignKey('courses.id'), nullable=False)

    # Relationships
    course = relationship("Course", back_populates="students")
    marks = relationship("Marks", back_populates="student", cascade="all, delete-orphan")
    attendance = relationship("Attendance", back_populates="student", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Student(id={self.id}, name='{self.name}')>"


class Marks(Base):
    """Mirrors Django's Marks model."""
    __tablename__ = 'marks'

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    student_id = Column(Integer, ForeignKey('students.id'), nullable=False)
    subject = Column(String(200), nullable=False)
    marks = Column(DECIMAL(5, 2), nullable=False)

    # Relationship back to student
    student = relationship("Student", back_populates="marks")

    def __repr__(self):
        return f"<Marks(student_id={self.student_id}, subject='{self.subject}', marks={self.marks})>"


class Attendance(Base):
    """Mirrors Django's Attendance model."""
    __tablename__ = 'attendance'

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    student_id = Column(Integer, ForeignKey('students.id'), nullable=False)
    date = Column(Date, nullable=False)
    status = Column(String(10), nullable=False, default='Present')

    # Relationship back to student
    student = relationship("Student", back_populates="attendance")

    def __repr__(self):
        return f"<Attendance(student_id={self.student_id}, date={self.date}, status='{self.status}')>"

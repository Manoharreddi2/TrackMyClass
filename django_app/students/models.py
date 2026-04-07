# ==============================================
# Students App - Database Models
# ==============================================
# Defines 4 models:
# 1. Course   - Available courses
# 2. Student  - Student info linked to a course
# 3. Marks    - Subject-wise marks for each student
# 4. Attendance - Daily attendance record
# ==============================================

from django.db import models


class Course(models.Model):
    """
    Represents an academic course.
    Example: "Computer Science", "Mathematics"
    """
    course_name = models.CharField(max_length=200, unique=True)

    class Meta:
        db_table = 'courses'           # Explicit table name for consistency
        ordering = ['course_name']     # Default alphabetical ordering

    def __str__(self):
        return self.course_name


class Student(models.Model):
    """
    Represents a student enrolled in a course.
    Each student belongs to exactly one course.
    """
    name = models.CharField(max_length=200, db_index=True)
    email = models.EmailField(unique=True, db_index=True)
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,       # Delete student if course is deleted
        related_name='students'          # Access students via course.students.all()
    )

    class Meta:
        db_table = 'students'
        ordering = ['name']

    def __str__(self):
        return f"{self.name} ({self.email})"


class Marks(models.Model):
    """
    Stores marks for a student in a particular subject.
    A student can have marks for multiple subjects.
    """
    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,       # Delete marks if student is deleted
        related_name='marks'             # Access marks via student.marks.all()
    )
    subject = models.CharField(max_length=200)
    marks = models.DecimalField(
        max_digits=5,
        decimal_places=2                # Supports marks like 98.50
    )

    class Meta:
        db_table = 'marks'
        ordering = ['student', 'subject']
        verbose_name_plural = 'Marks'   # Fix plural name in admin

    def __str__(self):
        return f"{self.student.name} - {self.subject}: {self.marks}"


class Attendance(models.Model):
    """
    Records daily attendance for a student.
    Status is either 'Present' or 'Absent'.
    """
    STATUS_CHOICES = [
        ('Present', 'Present'),
        ('Absent', 'Absent'),
    ]

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name='attendance'        # Access via student.attendance.all()
    )
    date = models.DateField()
    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,          # Dropdown in admin panel
        default='Present'
    )

    class Meta:
        db_table = 'attendance'
        ordering = ['-date', 'student']  # Most recent dates first
        verbose_name_plural = 'Attendance'
        # Prevent duplicate attendance records for same student on same date
        unique_together = ['student', 'date']

    def __str__(self):
        return f"{self.student.name} - {self.date} - {self.status}"

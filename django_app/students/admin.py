# ==============================================
# Students App - Admin Panel Configuration
# ==============================================
# Registers all models with Django Admin and
# customizes the display for better usability.
# ==============================================

from django.contrib import admin
from .models import Course, Student, Marks, Attendance


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    """Admin configuration for Course model."""
    list_display = ['id', 'course_name']           # Columns shown in list view
    search_fields = ['course_name']                 # Enable search by name
    list_per_page = 20                              # Pagination


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    """Admin configuration for Student model."""
    list_display = ['id', 'name', 'email', 'course']
    search_fields = ['name', 'email']               # Search by name or email
    list_filter = ['course']                         # Filter sidebar by course
    list_per_page = 20


@admin.register(Marks)
class MarksAdmin(admin.ModelAdmin):
    """Admin configuration for Marks model."""
    list_display = ['id', 'student', 'subject', 'marks']
    search_fields = ['student__name', 'subject']     # Search across relations
    list_filter = ['subject']                        # Filter by subject
    list_per_page = 20


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    """Admin configuration for Attendance model."""
    list_display = ['id', 'student', 'date', 'status']
    search_fields = ['student__name']
    list_filter = ['status', 'date']                 # Filter by status and date
    list_per_page = 20
    date_hierarchy = 'date'                          # Date navigation at top

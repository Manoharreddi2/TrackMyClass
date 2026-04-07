# ==============================================
# Django Project - URL Configuration
# ==============================================
# Maps URLs to views for:
# - Admin panel (/admin/)
# - Student app routes (auth pages)
# ==============================================

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    # Django Admin Panel
    path('admin/', admin.site.urls),

    # Student app URLs (login, register, home, etc.)
    path('', include('students.urls')),
]

# ==============================================
# Students App - URL Configuration
# ==============================================

from django.urls import path
from . import views

urlpatterns = [
    # Root URL redirects to home (or login if not authenticated)
    path('', views.home_view, name='home'),

    # Authentication URLs
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('register/', views.register_view, name='register'),

    # Home page (requires login)
    path('home/', views.home_view, name='home'),
]

# ==============================================
# Students App - Views
# ==============================================
# Handles user authentication:
# - Registration (sign up)
# - Login
# - Logout
# - Home page (protected, requires login)
# ==============================================

from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import RegistrationForm
from .models import Student, Course, Marks, Attendance


def register_view(request):
    """
    Handle user registration.
    GET  → Show registration form
    POST → Validate and create new user, then redirect to login
    """
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Account created successfully! Please login.')
            return redirect('login')
        else:
            # Show form errors
            messages.error(request, 'Please correct the errors below.')
    else:
        form = RegistrationForm()

    return render(request, 'students/register.html', {'form': form})


def login_view(request):
    """
    Handle user login.
    GET  → Show login form
    POST → Authenticate user and redirect to home
    """
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {username}!')
                return redirect('home')
            else:
                messages.error(request, 'Invalid username or password.')
        else:
            messages.error(request, 'Invalid username or password.')
    else:
        form = AuthenticationForm()

    return render(request, 'students/login.html', {'form': form})


def logout_view(request):
    """Log the user out and redirect to login page."""
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('login')


@login_required
def home_view(request):
    """
    Home page — only accessible to logged-in users.
    Shows summary statistics of the system.
    """
    context = {
        'total_students': Student.objects.count(),
        'total_courses': Course.objects.count(),
        'total_marks': Marks.objects.count(),
        'total_attendance': Attendance.objects.count(),
    }
    return render(request, 'students/home.html', context)

from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import CustomUser

def splash_screen(request):
    return render(request, 'splash.html', {'hide_sidebar': True})

def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard_home')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user:
            login(request, user)
            if user.role == 'admin' or user.is_superuser:
                return redirect('admin_dashboard')
            elif user.role == 'caretaker':
                return redirect('caretaker_dashboard')
            elif user.role == 'doctor':
                return redirect('doctor_dashboard')
            else:
                return redirect('eldo_dashboard')
        else:
            messages.error(request, "Invalid username or password.")
            
    return render(request, 'core/login.html', {'hide_sidebar': True})

@login_required
def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def dashboard_home(request):
    if request.user.role == 'admin' or request.user.is_superuser:
        return redirect('admin_dashboard')
    elif request.user.role == 'caretaker':
        return redirect('caretaker_dashboard')
    elif request.user.role == 'doctor':
        return redirect('doctor_dashboard')
    else:
        return redirect('eldo_dashboard')

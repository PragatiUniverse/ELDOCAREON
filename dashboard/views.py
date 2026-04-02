from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from core.models import CustomUser, EldoProfile, CaretakerProfile
from medications.models import Medication
from appointments.models import Appointment
from issues.models import IssueReport
from emergency.models import EmergencyAlert
from ml_engine.engine import analyze_user_health
from django.db.models import Q

@login_required
def caretaker_dashboard(request):
    if request.user.role == 'doctor':
        return redirect('doctor_dashboard')
    if request.user.role != 'caretaker' and not request.user.is_superuser:
        return redirect('eldo_dashboard')
    
    elderly_users = CustomUser.objects.filter(role='eldouser').prefetch_related('health_predictions')
    for user in elderly_users:
        analyze_user_health(user)
        
    recent_alerts = EmergencyAlert.objects.filter(is_resolved=False).order_by('-timestamp')[:5]
    pending_issues = IssueReport.objects.filter(status='pending').count()
    
    context = {
        'elderly_users': elderly_users,
        'recent_alerts': recent_alerts,
        'pending_issues': pending_issues,
    }
    return render(request, 'dashboard/caretaker.html', context)

@login_required
def admin_dashboard(request):
    if not request.user.is_superuser and request.user.role != 'admin':
        return redirect('dashboard_home')
    
    total_eldos = CustomUser.objects.filter(role='eldouser').count()
    total_caretakers = CustomUser.objects.filter(role='caretaker').count()
    active_alerts = EmergencyAlert.objects.filter(is_resolved=False).count()
    
    context = {
        'total_eldos': total_eldos,
        'total_caretakers': total_caretakers,
        'active_alerts': active_alerts,
        'total_appointments': Appointment.objects.count(),
        'pending_issues': IssueReport.objects.filter(status='pending').count()
    }
    return render(request, 'dashboard/admin.html', context)

@login_required
def eldo_dashboard(request):
    if request.user.role == 'doctor':
        return redirect('doctor_dashboard')
    if request.user.role != 'eldouser' and not request.user.is_superuser:
        return redirect('caretaker_dashboard')
    
    medications = Medication.objects.filter(user=request.user, status='pending')
    appointments = Appointment.objects.filter(user=request.user, status='scheduled').order_by('date', 'time')[:3]
    
    context = {
        'medications': medications,
        'appointments': appointments,
    }
    return render(request, 'dashboard/eldo.html', context)

@login_required
def doctor_dashboard(request):
    if request.user.role != 'doctor' and not request.user.is_superuser:
        return redirect('eldo_dashboard')
    
    # Get doctor's appointments - try to match by doctor name or by linked doctor
    doctor_name = request.user.get_full_name() or request.user.username
    appointments = Appointment.objects.filter(
        Q(doctor_name=doctor_name) | Q(doctor__name=doctor_name),
        status='scheduled'
    ).order_by('date', 'time').distinct()
    
    completed_appointments = Appointment.objects.filter(
        Q(doctor_name=doctor_name) | Q(doctor__name=doctor_name),
        status='completed'
    ).count()
    
    total_patients = CustomUser.objects.filter(role='eldouser').count()
    
    context = {
        'appointments': appointments,
        'completed_appointments': completed_appointments,
        'total_patients': total_patients,
    }
    return render(request, 'dashboard/doctor.html', context)

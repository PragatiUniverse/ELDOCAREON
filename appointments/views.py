from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from .models import Appointment, Doctor
from notifications.models import Notification

import uuid

@login_required
def appointment_list(request):
    appts = Appointment.objects.filter(user=request.user).order_by('date','time')
    doctors = Doctor.objects.all()
    return render(request, 'appointments/list.html', {'appointments': appts, 'doctors': doctors})

@login_required
def book_appointment(request):
    if request.method == 'POST':
        doctor_id = request.POST.get('doctor_id')
        date = request.POST.get('date')
        time = request.POST.get('time')
        appt_type = request.POST.get('appointment_type', 'in-person')
        
        doctor = get_object_or_404(Doctor, id=doctor_id)
        
        # Conflict Check
        is_busy = Appointment.objects.filter(doctor=doctor, date=date, time=time).exists()
        if is_busy:
            # Create SMS-style notification
            Notification.objects.create(
                user=request.user,
                message=f"SMS Alert: The slot for Dr. {doctor.name} on {date} at {time} is already booked. Please try another slot."
            )
            return JsonResponse({
                'status': 'conflict', 
                'message': f'Dr. {doctor.name} is busy at this time. Please try another slot.'
            })

        meeting_id = str(uuid.uuid4())[:8] if appt_type == 'video-call' else None
        
        appt = Appointment.objects.create(
            user=request.user,
            doctor=doctor,
            doctor_name=doctor.name,
            date=date,
            time=time,
            appointment_type=appt_type,
            meeting_id=meeting_id,
            status='scheduled'
        )
        return JsonResponse({'status': 'success', 'appt_id': appt.id})
    return JsonResponse({'status': 'failed'}, status=400)

@login_required
def video_call_room(request, meeting_id):
    appointment = get_object_or_404(Appointment, meeting_id=meeting_id)
    return render(request, 'appointments/video_room.html', {'appointment': appointment})

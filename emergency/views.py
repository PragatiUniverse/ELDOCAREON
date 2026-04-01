from django.shortcuts import render
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from .models import EmergencyAlert
from channels.layers import get_channel_layer
from asgiref.sync import async_to_sync
from django.utils import timezone

@login_required
def trigger_sos(request):
    if request.method == 'POST':
        alert = EmergencyAlert.objects.create(
            user=request.user,
            severity='critical',
            message='CRITICAL SOS TRIGGERED FROM DASHBOARD'
        )
        
        # Broadcast via WebSockets
        channel_layer = get_channel_layer()
        async_to_sync(channel_layer.group_send)(
            "caretakers",
            {
                "type": "emergency_alert",
                "message": "CRITICAL SOS ALERT TRIGGERED!",
                "user": request.user.get_full_name() or request.user.username,
                "timestamp": timezone.now().strftime('%H:%M:%S'),
            }
        )
        
        return JsonResponse({'status': 'success', 'alert_id': alert.id})
    return JsonResponse({'status': 'failed'}, status=400)

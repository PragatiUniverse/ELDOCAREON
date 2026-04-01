from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from .models import Medication
from django.utils import timezone

@login_required
def medication_list(request):
    meds = Medication.objects.filter(user=request.user).order_by('scheduled_time')
    return render(request, 'medications/list.html', {'medications': meds})

@login_required
def mark_as_taken(request, med_id):
    if request.method == 'POST':
        med = get_object_or_404(Medication, id=med_id, user=request.user)
        med.status = 'taken'
        med.last_taken = timezone.now()
        med.save()
        return JsonResponse({'status': 'success'})
    return JsonResponse({'status': 'failed'}, status=400)

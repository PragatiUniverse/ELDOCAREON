from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from .models import IssueReport

@login_required
def issue_list(request):
    issues = IssueReport.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'issues/list.html', {'issues': issues})

@login_required
def submit_issue(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        
        issue = IssueReport.objects.create(
            user=request.user,
            title=title,
            description=description,
            status='pending'
        )
        return JsonResponse({'status': 'success', 'issue_id': issue.id})
    return JsonResponse({'status': 'failed'}, status=400)

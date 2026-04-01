from django.urls import path
from . import views

urlpatterns = [
    path('list/', views.issue_list, name='issue_list'),
    path('submit/', views.submit_issue, name='submit_issue'),
]

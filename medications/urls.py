from django.urls import path
from . import views

urlpatterns = [
    path('list/', views.medication_list, name='medication_list'),
    path('mark-taken/<int:med_id>/', views.mark_as_taken, name='mark_as_taken'),
]

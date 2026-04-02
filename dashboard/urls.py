from django.urls import path
from . import views

urlpatterns = [
    path('caretaker/', views.caretaker_dashboard, name='caretaker_dashboard'),
    path('eldo/', views.eldo_dashboard, name='eldo_dashboard'),
    path('admin/', views.admin_dashboard, name='admin_dashboard'),
    path('doctor/', views.doctor_dashboard, name='doctor_dashboard'),
]

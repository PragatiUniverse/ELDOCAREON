from django.urls import path
from . import views

urlpatterns = [
    path('list/', views.appointment_list, name='appointment_list'),
    path('book/', views.book_appointment, name='book_appointment'),
    path('video-call/<str:meeting_id>/', views.video_call_room, name='video_call_room'),
]

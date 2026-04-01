from django.urls import path
from . import views

urlpatterns = [
    path('memory/', views.memory_game, name='memory_game'),
    path('puzzle/', views.puzzle_game, name='puzzle_game'),
    path('record-score/', views.record_score, name='record_score'),
]

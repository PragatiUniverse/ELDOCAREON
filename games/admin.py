from django.contrib import admin
from .models import GameScore

@admin.register(GameScore)
class GameScoreAdmin(admin.ModelAdmin):
    list_display = ('user', 'game_type', 'score', 'played_at')
    list_filter = ('game_type', 'played_at')
    search_fields = ('game_type', 'user__username')

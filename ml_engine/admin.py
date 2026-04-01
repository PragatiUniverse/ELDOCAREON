from django.contrib import admin
from .models import HealthPrediction

@admin.register(HealthPrediction)
class HealthPredictionAdmin(admin.ModelAdmin):
    list_display = ('user', 'risk_level', 'created_at')
    list_filter = ('risk_level', 'created_at')
    search_fields = ('user__username', 'prediction_summary')

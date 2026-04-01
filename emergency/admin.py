from django.contrib import admin
from .models import EmergencyAlert

@admin.register(EmergencyAlert)
class EmergencyAlertAdmin(admin.ModelAdmin):
    list_display = ('user', 'severity', 'timestamp', 'is_resolved')
    list_filter = ('severity', 'is_resolved')
    search_fields = ('user__username',)

from django.contrib import admin
from .models import Medication

@admin.register(Medication)
class MedicationAdmin(admin.ModelAdmin):
    list_display = ('name', 'user', 'dosage', 'scheduled_time', 'status')
    list_filter = ('status',)
    search_fields = ('name', 'user__username')

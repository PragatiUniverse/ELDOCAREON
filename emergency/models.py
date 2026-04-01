from django.db import models
from django.conf import settings

class EmergencyAlert(models.Model):
    SEVERITY_CHOICES = (
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
        ('critical', 'Critical'),
    )
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='emergency_alerts')
    message = models.TextField(default="Emergency Alert Triggered!")
    severity = models.CharField(max_length=10, choices=SEVERITY_CHOICES, default='critical')
    is_resolved = models.BooleanField(default=False)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"SOS by {self.user.username} at {self.timestamp}"

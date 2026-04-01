from django.db import models
from django.conf import settings

class HealthPrediction(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='health_predictions')
    risk_level = models.CharField(max_length=20, default='low')
    prediction_summary = models.TextField()
    detected_patterns = models.JSONField(default=dict)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - Risk: {self.risk_level}"

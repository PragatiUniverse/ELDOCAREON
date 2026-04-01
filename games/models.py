from django.db import models
from django.conf import settings

class GameScore(models.Model):
    GAME_CHOICES = (
        ('memory', 'Memory Game'),
        ('puzzle', 'Puzzle'),
    )
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='game_scores')
    game_type = models.CharField(max_length=20, choices=GAME_CHOICES)
    score = models.IntegerField(default=0)
    played_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.get_game_type_display()}: {self.score}"

from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from apps.users.models import CustomUser


class Rating(models.Model):
    rater = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='ratings_given')
    rated_user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='ratings_received')
    score = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    comment = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'ratings'
        ordering = ['-created_at']
        unique_together = ('rater', 'rated_user')
    
    def __str__(self):
        return f"{self.rater.username} rated {self.rated_user.username}: {self.score}/5"

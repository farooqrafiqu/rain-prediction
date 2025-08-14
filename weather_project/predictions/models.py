from django.db import models
from accounts.models import CustomUser
import json
from datetime import date

class PredictionRequest(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    location = models.CharField(max_length=100)
    date_requested = models.DateField()
    prediction_result = models.JSONField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def save(self, *args, **kwargs):
        # Convert date to string if needed in prediction_result
        if isinstance(self.prediction_result, dict) and 'date' in self.prediction_result:
            if isinstance(self.prediction_result['date'], date):
                self.prediction_result['date'] = self.prediction_result['date'].isoformat()
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.user.username} - {self.location} - {self.date_requested}"
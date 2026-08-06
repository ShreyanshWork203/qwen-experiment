from django.db import models


class Activity(models.Model):
    """Model to store request metadata for health check API calls."""
    
    endpoint = models.CharField(max_length=255)
    method = models.CharField(max_length=10)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.TextField(blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'activities'
        ordering = ['-timestamp']
    
    def __str__(self):
        return f"{self.method} {self.endpoint} at {self.timestamp}"

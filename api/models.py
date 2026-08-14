from django.db import models


class Endpoint(models.Model):
    """Normalized table for API endpoints."""

    path = models.CharField(max_length=255, unique=True)

    class Meta:
        db_table = 'endpoints'
        ordering = ['path']

    def __str__(self) -> str:
        return self.path


class UserAgent(models.Model):
    """Normalized table for user agent strings."""

    user_agent = models.TextField(unique=True)

    class Meta:
        db_table = 'user_agents'

    def __str__(self) -> str:
        return self.user_agent[:100] if len(self.user_agent) > 100 else self.user_agent


class RequestLog(models.Model):
    """Log of API requests, referencing normalized Endpoint and UserAgent tables."""

    endpoint = models.ForeignKey(
        Endpoint,
        on_delete=models.CASCADE,
        related_name='request_logs',
    )
    method = models.CharField(max_length=10)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.ForeignKey(
        UserAgent,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='request_logs',
    )
    timestamp = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'request_logs'
        ordering = ['-timestamp']

    def __str__(self) -> str:
        return f"{self.method} {self.endpoint.path} at {self.timestamp}"

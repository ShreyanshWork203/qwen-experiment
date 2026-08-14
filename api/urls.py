from django.urls import URLPattern, path

from .views import health_check, server_time

urlpatterns: list[URLPattern] = [
    path('v1/health', health_check, name='health_check'),
    path('time', server_time, name='server_time'),
]

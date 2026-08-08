from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.utils import timezone
from zoneinfo import ZoneInfo

from .models import Activity


@require_http_methods(["GET"])
def health_check(request):
    """Health check API endpoint that logs request metadata to activities table."""
    
    # Store request metadata in activities table
    Activity.objects.create(
        endpoint=request.path,
        method=request.method,
        ip_address=get_client_ip(request),
        user_agent=request.META.get('HTTP_USER_AGENT', '')[:1000],  # Limit length
    )
    
    return JsonResponse({
        'status': 'healthy',
        'timestamp': timezone.now().isoformat()
    })


@require_http_methods(["GET"])
def server_time(request):
    """Return the current server time in Indian Standard Time (IST)."""
    current_time = timezone.now().astimezone(ZoneInfo('Asia/Kolkata'))

    return JsonResponse({
        'time': current_time.isoformat(),
        'timezone': 'IST',
    })


def get_client_ip(request):
    """Extract client IP address from request."""
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')
    return ip

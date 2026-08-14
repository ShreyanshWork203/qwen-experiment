from django.http import HttpRequest, JsonResponse
from django.views.decorators.http import require_http_methods
from django.utils import timezone
from zoneinfo import ZoneInfo

from .models import Endpoint, UserAgent, RequestLog


@require_http_methods(["GET"])
def health_check(request: HttpRequest) -> JsonResponse:
    """Health check API endpoint that logs request metadata across normalized tables."""

    # Get or create normalized Endpoint
    endpoint, _ = Endpoint.objects.get_or_create(path=request.path)

    # Get or create normalized UserAgent (limit length for safety)
    ua_string = request.META.get('HTTP_USER_AGENT', '')[:1000]
    user_agent = None
    if ua_string:
        user_agent, _ = UserAgent.objects.get_or_create(user_agent=ua_string)

    # Store request log with foreign keys
    RequestLog.objects.create(
        endpoint=endpoint,
        method=request.method,
        ip_address=get_client_ip(request),
        user_agent=user_agent,
    )

    return JsonResponse({
        'status': 'healthy',
        'timestamp': timezone.now().isoformat()
    })


@require_http_methods(["GET"])
def server_time(request: HttpRequest) -> JsonResponse:
    """Return the current server time in Indian Standard Time (IST)."""
    current_time = timezone.now().astimezone(ZoneInfo('Asia/Kolkata'))

    return JsonResponse({
        'time': current_time.isoformat(),
        'timezone': 'IST',
    })


def get_client_ip(request: HttpRequest) -> str | None:
    """Extract client IP address from request."""
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')
    return ip

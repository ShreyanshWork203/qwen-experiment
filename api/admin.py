from django.contrib import admin

from .models import Endpoint, UserAgent, RequestLog


@admin.register(Endpoint)
class EndpointAdmin(admin.ModelAdmin):
    list_display: tuple[str, ...] = ('path',)
    search_fields: tuple[str, ...] = ('path',)


@admin.register(UserAgent)
class UserAgentAdmin(admin.ModelAdmin):
    list_display: tuple[str, ...] = ('user_agent',)
    search_fields: tuple[str, ...] = ('user_agent',)


@admin.register(RequestLog)
class RequestLogAdmin(admin.ModelAdmin):
    list_display: tuple[str, ...] = ('method', 'endpoint', 'ip_address', 'timestamp')
    list_filter: tuple[str, ...] = ('method', 'timestamp')
    search_fields: tuple[str, ...] = ('endpoint__path', 'ip_address', 'user_agent__user_agent')
    readonly_fields: tuple[str, ...] = ('timestamp',)

from django.contrib import admin

from .models import Endpoint, UserAgent, RequestLog


@admin.register(Endpoint)
class EndpointAdmin(admin.ModelAdmin):
    list_display = ('path',)
    search_fields = ('path',)


@admin.register(UserAgent)
class UserAgentAdmin(admin.ModelAdmin):
    list_display = ('user_agent',)
    search_fields = ('user_agent',)


@admin.register(RequestLog)
class RequestLogAdmin(admin.ModelAdmin):
    list_display = ('method', 'endpoint', 'ip_address', 'timestamp')
    list_filter = ('method', 'timestamp')
    search_fields = ('endpoint__path', 'ip_address', 'user_agent__user_agent')
    readonly_fields = ('timestamp',)

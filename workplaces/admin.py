from django.contrib import admin

# Register your models here.

from .models import Workplace


@admin.register(Workplace)
class WorkplaceAdmin(admin.ModelAdmin):
    """
    Административный интерфейс для модели Workplace.
    """
    list_display = ["name", "location", "created_at"]
    list_filter = ["created_at"]
    search_fields = ["name", "location"]
    ordering = ["name"]
    
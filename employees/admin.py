from django.contrib import admin

# Register your models here.

from .models import Employee


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    """
    Административный интерфейс для модели Employee.
    """
    list_display = ["last_name", "first_name", "position", "workplace", "hire_date"]
    list_filter = ["position", "hire_date", "workplace"]
    search_fields = ["last_name", "first_name", "position"]
    ordering = ["last_name", "first_name"]
    
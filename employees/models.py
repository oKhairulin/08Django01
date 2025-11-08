from django.db import models
from workplaces.models import Workplace

class Employee(models.Model):
    first_name = models.CharField(max_length=50, verbose_name="Имя")
    last_name = models.CharField(max_length=50, verbose_name="Фамилия")
    position = models.CharField(max_length=100, verbose_name="Должность")
    workplace = models.ForeignKey(Workplace, on_delete=models.CASCADE, related_name="employees", verbose_name="Рабочее место")
    email = models.EmailField(blank=True, verbose_name="Email")
    hire_date = models.DateField(verbose_name="Дата приема на работу")

    class Meta:
        verbose_name = "Сотрудник"
        verbose_name_plural = "Сотрудники"
        ordering = ["last_name", "first_name"]

    def __str__(self):
        return f"{self.last_name} {self.first_name}"
    
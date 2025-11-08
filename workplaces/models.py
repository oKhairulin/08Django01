from django.db import models

class Workplace(models.Model):
    name = models.CharField(max_length=100, verbose_name="Название рабочего места")
    location = models.CharField(max_length=200, verbose_name="Местоположение")
    description = models.TextField(blank=True, verbose_name="Описание")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")

    class Meta:
        verbose_name = "Рабочее место"
        verbose_name_plural = "Рабочие места"
        ordering = ["name"]

    def __str__(self):
        return self.name
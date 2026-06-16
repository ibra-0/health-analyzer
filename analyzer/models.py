from django.db import models

class AnalysisTask(models.Model):
    STATUS_CHOICES = (
        ('pending', 'В обработке'),
        ('completed', 'Готово'),
        ('failed', 'Ошибка'),
    )
#Ъранение данных
    age = models.IntegerField(verbose_name='Возраст')
    blood_pressure = models.IntegerField(verbose_name='Систолическое давление')
    blood_sugar = models.FloatField(verbose_name='Сахар в крови')
    
# Служебные поля
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    result = models.TextField(blank=True, null=True, verbose_name='Результат ИИ')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Task {self.id} - {self.status}"
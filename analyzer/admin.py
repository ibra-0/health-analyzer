from django.contrib import admin
from .models import AnalysisTask

@admin.register(AnalysisTask)
class AnalysisTaskAdmin(admin.ModelAdmin):
    list_display = ('id', 'age', 'blood_pressure', 'blood_sugar', 'status', 'created_at')
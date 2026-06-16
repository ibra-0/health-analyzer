from rest_framework import serializers
from .models import AnalysisTask

class AnalysisTaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = AnalysisTask
        fields = ['id', 'age', 'blood_pressure', 'blood_sugar', 'status', 'result', 'created_at']
        read_only_fields = ['id', 'status', 'result', 'created_at']
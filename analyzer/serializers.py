from rest_framework import serializers
from .models import AnalysisTask

class AnalysisTaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = AnalysisTask
        fields = '__all__'
        read_only_fields = ['status', 'result', 'created_at']

    def validate_age(self, value):
        if value < 0 or value > 120:
            raise serializers.ValidationError("Возраст должен быть от 0 до 120 лет.")
        return value

    def validate_blood_pressure(self, value):
        if value < 50 or value > 250:
            raise serializers.ValidationError("Давление вне допустимых медицинских пределов (50-250).")
        return value

    def validate_blood_sugar(self, value):
        if value < 1.0 or value > 30.0:
            raise serializers.ValidationError("Сахар должен быть в диапазоне 1.0 - 30.0.")
        return value
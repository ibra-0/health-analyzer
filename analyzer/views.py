import threading
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from .models import AnalysisTask
from .serializers import AnalysisTaskSerializer
from .services import run_health_analysis

class AnalyzeDataView(APIView):
    def post(self, request):
# 1. Принимаем данные от пользователя и прогоняем через сериализатор
        serializer = AnalysisTaskSerializer(data=request.data)
        
# 2. Если данные правильные
        if serializer.is_valid():
            # Сохраняем в бд
            task = serializer.save()
            thread = threading.Thread(target=run_health_analysis, args=(task,))
            thread.start()
            return Response(
                {'task_id': task.id, 'status': task.status, 'message': 'Задача принята в работу'}, 
                status=status.HTTP_201_CREATED
            )
        #Ошибка 
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class TaskResultView(APIView):
    def get(self, request, task_id):
        # Ищем задачу по ID
        task = get_object_or_404(AnalysisTask, id=task_id)
        # Переводим в JSON и отдаем
        serializer = AnalysisTaskSerializer(task)
        return Response(serializer.data)
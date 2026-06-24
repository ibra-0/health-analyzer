import threading
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from .models import AnalysisTask
from .serializers import AnalysisTaskSerializer
from .services import run_health_analysis
from rest_framework import generics
from django_filters.rest_framework import DjangoFilterBackend

class AnalyzeDataView(APIView):
    def post(self, request):
        serializer = AnalysisTaskSerializer(data=request.data)
        
        if serializer.is_valid():
            task = serializer.save()
            thread = threading.Thread(target=run_health_analysis, args=(task,))
            thread.start()
            return Response(
                {'task_id': task.id, 'status': task.status, 'message': 'Задача принята в работу'}, 
                status=status.HTTP_201_CREATED
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class TaskResultView(APIView):
    def get(self, request, task_id):
        task = get_object_or_404(AnalysisTask, id=task_id)
        serializer = AnalysisTaskSerializer(task)
        return Response(serializer.data)

class AnalysisHistoryView(generics.ListAPIView):
    queryset = AnalysisTask.objects.all().order_by('-created_at') # Сортируем: новые сверху
    serializer_class = AnalysisTaskSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['status']

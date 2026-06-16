from django.urls import path
from .views import AnalyzeDataView, TaskResultView

urlpatterns = [
    path('analyze/', AnalyzeDataView.as_view(), name='analyze_data'),
    path('results/<int:task_id>/', TaskResultView.as_view(), name='task_result'),
]
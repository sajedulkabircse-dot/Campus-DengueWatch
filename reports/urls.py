from django.urls import path
from . import workflow
from .views import HeatmapView, ReportCreateView

urlpatterns = [
    path('', HeatmapView.as_view(), name='heatmap'),
    path('report/', ReportCreateView.as_view(), name='report_create'),
    path('dashboard/', workflow.dashboard, name='dashboard'),
    path('dashboard/<int:pk>/assign/', workflow.assign, name='assign'),
    path('dashboard/<int:pk>/spray/', workflow.spray, name='spray'),
    path('dashboard/<int:pk>/delete/', workflow.delete, name='delete'),
]


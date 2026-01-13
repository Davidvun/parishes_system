from django.urls import path
from . import views

app_name = 'reports'

urlpatterns = [
    path('', views.ReportsDashboardView.as_view(), name='dashboard'),
    path('events/<int:pk>/pdf/', views.EventPDFReportView.as_view(), name='event_pdf_report'),
]

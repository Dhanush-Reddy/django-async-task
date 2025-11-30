from django.urls import path
from .views import health_check, submit_job, get_task_status

urlpatterns = [
    path('health/', health_check, name='health_check'),
    path('generate-report/', submit_job, name='submit_job'),
    path('task-status/<str:task_id>/', get_task_status, name='get_task_status'),
]

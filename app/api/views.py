from rest_framework.decorators import api_view
from rest_framework.response import Response
from app.tasks.sample_tasks import generate_report
from celery.result import AsyncResult

@api_view(['GET'])
def health_check(request):
    return Response({"status": "healthy"})

@api_view(['POST'])
def submit_job(request):
    report_type = request.data.get('report_type', 'default')
    parameters = request.data.get('parameters', {})
    
    # Enqueue the task
    task = generate_report.delay(report_type, parameters)
    
    return Response({
        "task_id": task.id,
        "message": "Job submitted successfully"
    })

@api_view(['GET'])
def get_task_status(request, task_id):
    task_result = AsyncResult(task_id)
    result = {
        "task_id": task_id,
        "status": task_result.status,
        "result": task_result.result if task_result.ready() else None
    }
    return Response(result)


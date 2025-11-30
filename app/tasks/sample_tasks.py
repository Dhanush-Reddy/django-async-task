import time
from celery import shared_task

@shared_task
def generate_report(report_type, parameters):
    """
    Simulates a heavy background task.
    """
    print(f"Starting report generation: {report_type} with params {parameters}")
    # Simulate heavy work
    time.sleep(10) 
    result = f"Report {report_type} generated successfully."
    return {"status": "completed", "result": result}

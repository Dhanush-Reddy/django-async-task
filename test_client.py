import requests
import time
import sys

BASE_URL = "http://localhost:8000/api"

def submit_job():
    print("Submitting job...")
    url = f"{BASE_URL}/generate-report/"
    payload = {
        "report_type": "sales_report",
        "parameters": {"year": 2024, "month": "November"}
    }
    try:
        response = requests.post(url, json=payload)
        response.raise_for_status()
        data = response.json()
        print(f"Job submitted successfully! Task ID: {data['task_id']}")
        return data['task_id']
    except requests.exceptions.RequestException as e:
        print(f"Error submitting job: {e}")
        sys.exit(1)

def check_status(task_id):
    url = f"{BASE_URL}/task-status/{task_id}/"
    while True:
        try:
            response = requests.get(url)
            response.raise_for_status()
            data = response.json()
            status = data['status']
            print(f"Current Status: {status}")
            
            if status == 'SUCCESS':
                print("\nTask Completed!")
                print("Result:", data['result'])
                break
            elif status == 'FAILURE':
                print("\nTask Failed!")
                break
            
            time.sleep(2)
        except requests.exceptions.RequestException as e:
            print(f"Error checking status: {e}")
            break

if __name__ == "__main__":
    print("--- Async Task Client Test ---")
    task_id = submit_job()
    check_status(task_id)

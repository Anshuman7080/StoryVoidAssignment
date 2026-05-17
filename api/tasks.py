import time
from celery import shared_task
from .models import Task

@shared_task(bind=True, max_retries=3)
def process_media_task(self, task_id):
    try:
        task = Task.objects.get(id=task_id)
    except Task.DoesNotExist:
        return f"Task {task_id} not found."

    task.status = Task.Status.IN_PROGRESS
    task.save()

    try:
        # Simulate processing delay
        time.sleep(5)
        
        # Simulate some logic based on input
        input_data = task.input_data
        
        # Simulate failure condition for testing
        if input_data.get('simulate_error'):
            if self.request.retries < 2:
                raise Exception("Simulated processing error. Will retry.")
            else:
                raise Exception("Simulated processing error. Max retries reached.")

        result = {}
        if task.task_type == Task.TaskType.MOCK_SUMMARIZATION:
            text = input_data.get('text', '')
            result = {'summary': f"This is a mock summary of: {text[:20]}..."}
        elif task.task_type == Task.TaskType.MOCK_SENTIMENT_ANALYSIS:
            result = {'sentiment': 'positive', 'score': 0.95}
        elif task.task_type == Task.TaskType.MOCK_IMAGE_CAPTION:
            result = {'caption': 'A beautiful scenery of a sunset over the mountains.'}
        else:
            result = {'message': 'Processed successfully'}

        task.result_data = result
        task.status = Task.Status.COMPLETED
        task.save()
        return "Completed"

    except Exception as exc:
        task.error_message = str(exc)
        if self.request.retries >= self.max_retries:
            task.status = Task.Status.FAILED
            task.save()
        else:
            task.save()
            raise self.retry(exc=exc, countdown=2 ** self.request.retries)

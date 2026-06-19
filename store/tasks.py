from celery import shared_task
import time


@shared_task
def long_task():
    time.sleep(10)
    return "Done"
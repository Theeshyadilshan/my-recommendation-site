import os
from celery import Celery
from celery.schedules import crontab
from django.conf import settings


# Set the default Django settings module for the 'celery' program.
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')

app = Celery('core')

# Using a string here means the worker doesn't have to serialize
# the configuration object to child processes.
# - namespace='CELERY' means all celery-related configuration keys
#   should have a `CELERY_` prefix.
app.config_from_object('django.conf:settings', namespace='CELERY')

# Load task modules from all registered Django apps.
app.autodiscover_tasks()


app.conf.beat_schedule={
    'add-every-10-seconds':{
        'task':'make_suggestions',
        'schedule':10.0,
    }
}
# app.conf.beat_schedule={
#     'add-every-10-minutes':{
#         'task':'make_suggestions',
#         'schedule':crontab(minute='*/10'),
#     }
# }


@app.task(bind=True, ignore_result=True)
def debug_task(self):
    print(f'Request: {self.request!r}')
    

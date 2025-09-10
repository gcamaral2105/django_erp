import os
from celery import Celery

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'erp.settings.dev')
app = Celery('erp')
app.config_from_object('django.config:settings', namespace='CELERY')
app.autodiscover_tasks()
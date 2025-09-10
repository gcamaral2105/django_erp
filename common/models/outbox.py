from django.db import models

class OutboxEvent(models.Model):
    topic = models.CharField(max_length=120)
    payload = models.JSONField()
    created_at = models.DateTimeField(auto_now_add=True)
    processed_at = models.DateTimeField(null=True, blank=True)
    attempt_count = models.IntegerField(default=0)

    class Meta:
        db_table = 'outbox_event'
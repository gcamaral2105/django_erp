from __future__ import annotations

from django.db import models
from common.models.base import AuditBase, SoftDelete

# Create your models here.
class Mine(AuditBase, SoftDelete):
    """
    Mining site.
    """

    name = models.CharField(max_length=120, unique=True, db_index=True)
    code = models.CharField(max_length=24, null=True, blank=True)
    country = models.CharField(max_length=80, null=True, blank=True, db_index=True)

    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)

    berths = models.IntegerField(default=1)
    shiploaders = models.IntegerField(default=1)
    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = "mines"
        indexes = [
            models.Index(fields=["name", "country"], name="ix_mines_name_country"),
        ]

    def __str__(self) -> str:
        return f"<Mine id = {self.pk}"
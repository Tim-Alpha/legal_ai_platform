from django.conf import settings
from django.db import models

from apps.common.models import Organization, TimeStampedModel


class AuditActionTypes(models.TextChoices):
    DOCUMENT_CREATED = "document_created", "Document Created"
    VERSION_UPLOADED = "version_uploaded", "Version Uploaded"
    AI_QUERY = "ai_query", "AI Query"


class AuditLog(TimeStampedModel):
    actor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="audit_logs",
    )
    organization = models.ForeignKey(
        Organization,
        on_delete=models.CASCADE,
        related_name="audit_logs",
    )
    action_type = models.CharField(max_length=64, choices=AuditActionTypes.choices)
    target_object = models.CharField(max_length=255)
    metadata = models.JSONField(default=dict, blank=True)

    class Meta:
        indexes = [
            models.Index(fields=["organization", "created_at"]),
            models.Index(fields=["action_type", "created_at"]),
        ]



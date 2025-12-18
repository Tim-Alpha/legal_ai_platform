from django.conf import settings
from django.db import models

from apps.common.models import Organization, TimeStampedModel
from apps.documents.models import Document, DocumentVersion


class DocumentChat(TimeStampedModel):
    organization = models.ForeignKey(
        Organization,
        on_delete=models.CASCADE,
        related_name="chats",
    )
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="document_chats",
    )
    document = models.ForeignKey(
        Document,
        on_delete=models.CASCADE,
        related_name="chats",
    )
    document_version = models.ForeignKey(
        DocumentVersion,
        on_delete=models.PROTECT,
        related_name="chats",
    )
    question = models.TextField()
    response = models.TextField()

    class Meta:
        ordering = ["-created_at"]



from django.conf import settings
from django.db import models, transaction

from apps.common.models import Organization, TimeStampedModel


class Document(TimeStampedModel):
    organization = models.ForeignKey(
        Organization,
        on_delete=models.CASCADE,
        related_name="documents",
    )
    title = models.CharField(max_length=255)

    class Meta:
        indexes = [
            models.Index(fields=["organization"]),
        ]

    def __str__(self) -> str:
        return f"{self.title} ({self.organization})"

    @property
    def latest_version(self) -> "DocumentVersion | None":
        return self.versions.order_by("-version_number").first()


class DocumentVersion(TimeStampedModel):
    document = models.ForeignKey(
        Document,
        on_delete=models.CASCADE,
        related_name="versions",
    )
    version_number = models.PositiveIntegerField()
    full_text = models.TextField()
    uploaded_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="uploaded_document_versions",
    )
    reason_for_change = models.CharField(max_length=500, blank=True)

    class Meta:
        unique_together = ("document", "version_number")
        ordering = ["document", "version_number"]
        indexes = [
            models.Index(fields=["document", "version_number"]),
        ]

    def save(self, *args, **kwargs):
        # Enforce immutability after creation
        if self.pk:
            raise ValueError("DocumentVersion instances are immutable.")
        return super().save(*args, **kwargs)

    @classmethod
    def create_new_version(cls, document: Document, *, full_text: str, uploaded_by, reason_for_change: str = ""):
        with transaction.atomic():
            last = cls.objects.select_for_update().filter(document=document).order_by("-version_number").first()
            next_version = 1 if not last else last.version_number + 1
            return cls.objects.create(
                document=document,
                version_number=next_version,
                full_text=full_text,
                uploaded_by=uploaded_by,
                reason_for_change=reason_for_change,
            )



from django.db import models

from apps.common.models import Organization

# Organization model lives in apps.common.models.Organization
# This file can be extended later for org-specific settings.


class OrganizationSettings(models.Model):
    organization = models.OneToOneField(
        Organization,
        on_delete=models.CASCADE,
        related_name="settings",
    )
    # placeholder for future flags (e.g., AI provider, retention policies)



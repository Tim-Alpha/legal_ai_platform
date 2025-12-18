from django.db import models


class RoleChoices(models.TextChoices):
    ADMIN = "admin", "Admin"
    LAWYER = "lawyer", "Lawyer"
    VIEWER = "viewer", "Viewer"



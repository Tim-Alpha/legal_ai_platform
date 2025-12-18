from rest_framework.permissions import BasePermission

from apps.common.enums import RoleChoices
from apps.common.permissions import get_membership


class DocumentPermissions(BasePermission):
    """Document and version access rules.

    - Any authenticated member of the organization can read documents.
    - Only Admin/Lawyer can create documents and upload versions.
    """

    def has_permission(self, request, view):
        membership = get_membership(request.user)
        if not membership:
            return False

        if request.method in ("GET", "HEAD", "OPTIONS"):
            return True

        return membership.role in {RoleChoices.ADMIN, RoleChoices.LAWYER}

{
  "cells": [],
  "metadata": {
    "language_info": {
      "name": "python"
    }
  },
  "nbformat": 4,
  "nbformat_minor": 2
}
from django.db.models import QuerySet

from apps.common.models import Organization
from apps.documents.models import Document


def documents_for_org(org: Organization) -> QuerySet[Document]:
    return Document.objects.filter(organization=org)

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
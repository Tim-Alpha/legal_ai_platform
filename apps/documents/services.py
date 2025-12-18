from apps.audit.models import AuditActionTypes
from apps.audit.services import record_audit_event
from apps.common.models import Organization
from apps.documents.models import Document, DocumentVersion


def create_document_with_first_version(
    *,
    organization: Organization,
    title: str,
    full_text: str,
    uploaded_by,
    reason_for_change: str = "",
) -> Document:
    document = Document.objects.create(
        organization=organization,
        title=title,
    )
    version = DocumentVersion.create_new_version(
        document=document,
        full_text=full_text,
        uploaded_by=uploaded_by,
        reason_for_change=reason_for_change,
    )
    record_audit_event(
        actor=uploaded_by,
        organization=organization,
        action_type=AuditActionTypes.DOCUMENT_CREATED,
        target_object=f"document:{document.id}",
        metadata={"version_id": version.id, "title": title},
    )
    return document


def add_document_version(
    *,
    document: Document,
    full_text: str,
    uploaded_by,
    reason_for_change: str = "",
) -> DocumentVersion:
    version = DocumentVersion.create_new_version(
        document=document,
        full_text=full_text,
        uploaded_by=uploaded_by,
        reason_for_change=reason_for_change,
    )
    record_audit_event(
        actor=uploaded_by,
        organization=document.organization,
        action_type=AuditActionTypes.VERSION_UPLOADED,
        target_object=f"document:{document.id}",
        metadata={"version_id": version.id},
    )
    return version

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
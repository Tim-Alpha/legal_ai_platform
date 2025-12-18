from drf_spectacular.utils import extend_schema, extend_schema_view
from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from apps.common.permissions import get_membership
from apps.documents.permissions import DocumentPermissions
from apps.documents.selectors import documents_for_org
from apps.documents.serializers import (
    DocumentCreateSerializer,
    DocumentSerializer,
    DocumentVersionCreateSerializer,
    DocumentVersionSerializer,
)
from apps.documents.services import add_document_version, create_document_with_first_version


@extend_schema_view(
    list=extend_schema(
        summary="List documents",
        description="Retrieve a list of documents in your organization.",
        tags=["Documents"],
    ),
    retrieve=extend_schema(
        summary="Retrieve document",
        description="Get details of a specific document including its latest version.",
        tags=["Documents"],
    ),
    create=extend_schema(
        summary="Create document",
        description="Create a new document with its initial version (version 1). **Admin/Lawyer only.**",
        tags=["Documents"],
    ),
)
class DocumentViewSet(viewsets.ReadOnlyModelViewSet):
    """
    Document list/retrieve plus version management.

    Documents are immutable-versioned entities. Each document can have multiple versions,
    and versions cannot be modified after creation.
    """

    serializer_class = DocumentSerializer
    permission_classes = [DocumentPermissions]

    def get_queryset(self):
        membership = get_membership(self.request.user)
        if not membership:
            return self.serializer_class.Meta.model.objects.none()
        return documents_for_org(membership.organization)

    def create(self, request, *args, **kwargs):
        serializer = DocumentCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        membership = get_membership(request.user)
        assert membership is not None

        document = create_document_with_first_version(
            organization=membership.organization,
            title=serializer.validated_data["title"],
            full_text=serializer.validated_data["full_text"],
            uploaded_by=request.user,
            reason_for_change=serializer.validated_data.get("reason_for_change", ""),
        )
        output = DocumentSerializer(document)
        return Response(output.data, status=status.HTTP_201_CREATED)

    @extend_schema(
        summary="Create document version",
        description="Upload a new immutable version of a document. **Admin/Lawyer only.** Version numbers are auto-incremented.",
        tags=["Documents"],
    )
    @action(detail=True, methods=["post"], url_path="versions")
    def create_version(self, request, pk=None):
        document = self.get_object()
        serializer = DocumentVersionCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        version = add_document_version(
            document=document,
            full_text=serializer.validated_data["full_text"],
            uploaded_by=request.user,
            reason_for_change=serializer.validated_data.get("reason_for_change", ""),
        )
        output = DocumentVersionSerializer(version)
        return Response(output.data, status=status.HTTP_201_CREATED)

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
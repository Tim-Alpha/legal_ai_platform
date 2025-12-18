from rest_framework import serializers

from apps.documents.models import Document, DocumentVersion


class DocumentVersionSerializer(serializers.ModelSerializer):
    class Meta:
        model = DocumentVersion
        fields = [
            "id",
            "version_number",
            "full_text",
            "uploaded_by",
            "created_at",
            "reason_for_change",
        ]
        read_only_fields = ["id", "version_number", "uploaded_by", "created_at"]


class DocumentSerializer(serializers.ModelSerializer):
    latest_version = DocumentVersionSerializer(read_only=True)

    class Meta:
        model = Document
        fields = ["id", "title", "organization", "created_at", "updated_at", "latest_version"]
        read_only_fields = ["id", "organization", "created_at", "updated_at", "latest_version"]


class DocumentCreateSerializer(serializers.Serializer):
    title = serializers.CharField(max_length=255)
    full_text = serializers.CharField()
    reason_for_change = serializers.CharField(max_length=500, required=False, allow_blank=True)


class DocumentVersionCreateSerializer(serializers.Serializer):
    full_text = serializers.CharField()
    reason_for_change = serializers.CharField(max_length=500, required=False, allow_blank=True)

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
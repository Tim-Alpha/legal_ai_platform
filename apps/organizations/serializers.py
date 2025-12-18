from drf_spectacular.utils import extend_schema_serializer
from rest_framework import serializers

from apps.common.models import Organization


@extend_schema_serializer(
    description="Organization details including name and timestamps."
)
class OrganizationSerializer(serializers.ModelSerializer):
    name = serializers.CharField(help_text="Organization name (must be unique)")

    class Meta:
        model = Organization
        fields = ["id", "name", "created_at", "updated_at"]
        read_only_fields = ["id", "created_at", "updated_at"]


@extend_schema_serializer(
    description="Data required to create a new organization."
)
class OrganizationCreateSerializer(serializers.ModelSerializer):
    name = serializers.CharField(
        help_text="Organization name (must be unique across all organizations)"
    )

    class Meta:
        model = Organization
        fields = ["name"]


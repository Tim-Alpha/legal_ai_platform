from drf_spectacular.utils import extend_schema, extend_schema_view
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from apps.common.models import Organization
from apps.common.permissions import get_membership
from apps.organizations.permissions import OrganizationPermissions
from apps.organizations.serializers import (
    OrganizationCreateSerializer,
    OrganizationSerializer,
)


@extend_schema_view(
    list=extend_schema(
        summary="List organizations",
        description="Retrieve a list of organizations. Admins see all organizations; others see only their own organization.",
        tags=["Organizations"],
    ),
    create=extend_schema(
        summary="Create organization",
        description="Create a new organization. **Admin only.**",
        tags=["Organizations"],
    ),
    retrieve=extend_schema(
        summary="Retrieve organization",
        description="Get details of a specific organization.",
        tags=["Organizations"],
    ),
    update=extend_schema(
        summary="Update organization",
        description="Update an organization. **Admin only.**",
        tags=["Organizations"],
    ),
    partial_update=extend_schema(
        summary="Partially update organization",
        description="Partially update an organization. **Admin only.**",
        tags=["Organizations"],
    ),
    destroy=extend_schema(
        summary="Delete organization",
        description="Delete an organization. **Admin only.**",
        tags=["Organizations"],
    ),
)
class OrganizationViewSet(viewsets.ModelViewSet):
    """
    CRUD operations for Organizations.

    Organizations are the top-level entities that contain users, documents, and chats.
    Each user belongs to exactly one organization via their Membership.
    """

    serializer_class = OrganizationSerializer
    permission_classes = [OrganizationPermissions]

    def get_queryset(self):
        membership = get_membership(self.request.user)
        if not membership:
            return Organization.objects.none()

        # Admins can see all orgs; others see only their own
        if membership.role == "admin":
            return Organization.objects.all()
        return Organization.objects.filter(id=membership.organization_id)

    def get_serializer_class(self):
        if self.action == "create":
            return OrganizationCreateSerializer
        return OrganizationSerializer


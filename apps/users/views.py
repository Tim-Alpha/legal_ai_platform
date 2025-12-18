from django.contrib.auth import get_user_model
from drf_spectacular.utils import extend_schema, extend_schema_view
from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from apps.common.models import Membership
from apps.common.permissions import get_membership
from apps.users.permissions import MembershipPermissions, UserManagementPermissions
from apps.users.serializers import (
    MembershipCreateSerializer,
    MembershipSerializer,
    UserCreateSerializer,
    UserSerializer,
)

User = get_user_model()


@extend_schema_view(
    list=extend_schema(
        summary="List users",
        description="Retrieve a list of users in your organization.",
        tags=["Users"],
    ),
    retrieve=extend_schema(
        summary="Retrieve user",
        description="Get details of a specific user.",
        tags=["Users"],
    ),
    create=extend_schema(
        summary="Create user",
        description="Create a new user account and automatically assign them to an organization with a role. **Admin only.** This creates both the User and Membership in one request.",
        tags=["Users"],
    ),
)
class UserViewSet(viewsets.ReadOnlyModelViewSet):
    """
    User management endpoints.

    Users are authenticated accounts that belong to organizations via Memberships.
    Each user has a role (admin, lawyer, or viewer) that determines their permissions.
    """

    serializer_class = UserSerializer
    permission_classes = [UserManagementPermissions]

    def get_queryset(self):
        membership = get_membership(self.request.user)
        if not membership:
            return User.objects.none()

        # Filter users by organization
        org_users = User.objects.filter(membership__organization=membership.organization)
        return org_users

    def create(self, request, *args, **kwargs):
        serializer = UserCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        output = UserSerializer(user)
        return Response(output.data, status=status.HTTP_201_CREATED)


@extend_schema_view(
    list=extend_schema(
        summary="List memberships",
        description="Retrieve a list of memberships in your organization.",
        tags=["Users"],
    ),
    create=extend_schema(
        summary="Create membership",
        description="Create a membership linking a user to an organization with a role. **Admin only.**",
        tags=["Users"],
    ),
    retrieve=extend_schema(
        summary="Retrieve membership",
        description="Get details of a specific membership.",
        tags=["Users"],
    ),
    update=extend_schema(
        summary="Update membership",
        description="Update a membership (e.g., change role). **Admin only.**",
        tags=["Users"],
    ),
    partial_update=extend_schema(
        summary="Partially update membership",
        description="Partially update a membership. **Admin only.**",
        tags=["Users"],
    ),
    destroy=extend_schema(
        summary="Delete membership",
        description="Delete a membership. **Admin only.**",
        tags=["Users"],
    ),
)
class MembershipViewSet(viewsets.ModelViewSet):
    """
    Membership management endpoints.

    Memberships link Users to Organizations with a specific role (admin, lawyer, or viewer).
    Each user must have exactly one membership (one-to-one relationship).
    """

    serializer_class = MembershipSerializer
    permission_classes = [MembershipPermissions]

    def get_queryset(self):
        membership = get_membership(self.request.user)
        if not membership:
            return Membership.objects.none()

        # Filter memberships by organization
        return Membership.objects.filter(organization=membership.organization)

    def get_serializer_class(self):
        if self.action == "create":
            return MembershipCreateSerializer
        return MembershipSerializer


from rest_framework.permissions import BasePermission

from apps.common.enums import RoleChoices
from apps.common.permissions import get_membership


class UserManagementPermissions(BasePermission):
    """
    Only Admins can create/update/delete users.
    All authenticated users can view users (scoped to their organization).
    """

    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False

        if request.method in ("GET", "HEAD", "OPTIONS"):
            return True

        membership = get_membership(request.user)
        if not membership:
            return False

        return membership.role == RoleChoices.ADMIN


class MembershipPermissions(BasePermission):
    """
    Only Admins can create/update/delete memberships.
    All authenticated users can view memberships (scoped to their organization).
    """

    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False

        if request.method in ("GET", "HEAD", "OPTIONS"):
            return True

        membership = get_membership(request.user)
        if not membership:
            return False

        return membership.role == RoleChoices.ADMIN


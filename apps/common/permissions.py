from rest_framework.permissions import BasePermission, SAFE_METHODS

from apps.common.enums import RoleChoices
from apps.common.models import Membership


def get_membership(user) -> Membership | None:
    if not user or not user.is_authenticated:
        return None
    try:
        return user.membership
    except Membership.DoesNotExist:
        return None


class IsInOrganization(BasePermission):
    """
    Base helper to ensure the user belongs to the same organization as the object.
    Implementations should override `get_object_org`.
    """

    def get_object_org(self, obj):
        raise NotImplementedError

    def has_object_permission(self, request, view, obj):
        membership = get_membership(request.user)
        if not membership:
            return False
        return self.get_object_org(obj) == membership.organization


class IsAdminOrLawyer(BasePermission):
    """Allow only Admin or Lawyer (e.g. for uploads, querying AI)."""

    def has_permission(self, request, view):
        membership = get_membership(request.user)
        if not membership:
            return False
        return membership.role in {RoleChoices.ADMIN, RoleChoices.LAWYER}


class ReadOnlyOrAdminLawyer(BasePermission):
    """
    Viewers can read; only Admin/Lawyer can modify.
    """

    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            # any authenticated member of org is handled by view/org filters
            return request.user and request.user.is_authenticated
        membership = get_membership(request.user)
        if not membership:
            return False
        return membership.role in {RoleChoices.ADMIN, RoleChoices.LAWYER}



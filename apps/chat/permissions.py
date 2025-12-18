from rest_framework.permissions import BasePermission

from apps.common.enums import RoleChoices
from apps.common.permissions import get_membership


class DocumentChatPermissions(BasePermission):
    """
    - Any member of the organization can list chat history.
    - Only Admin/Lawyer can create chat (query AI).
    """

    def has_permission(self, request, view):
        membership = get_membership(request.user)
        if not membership:
            return False

        if request.method in ("GET", "HEAD", "OPTIONS"):
            return True

        return membership.role in {RoleChoices.ADMIN, RoleChoices.LAWYER}



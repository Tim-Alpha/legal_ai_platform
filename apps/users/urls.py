from rest_framework.routers import DefaultRouter

from apps.users.views import MembershipViewSet, UserViewSet

router = DefaultRouter()
router.register(r"", UserViewSet, basename="user")
router.register(r"memberships", MembershipViewSet, basename="membership")

urlpatterns = router.urls


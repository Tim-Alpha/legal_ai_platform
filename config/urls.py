from django.contrib import admin
from django.urls import path, include
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView, SpectacularRedocView

from apps.common.auth_views import CustomTokenObtainPairView, CustomTokenRefreshView
from apps.common.views import HealthCheckView
from apps.chat.views import DocumentChatView, DocumentChatHistoryViewSet

document_chat_history = DocumentChatHistoryViewSet.as_view({"get": "list"})

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/health/", HealthCheckView.as_view(), name="health"),
    # JWT Authentication
    path("api/token/", CustomTokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("api/token/refresh/", CustomTokenRefreshView.as_view(), name="token_refresh"),
    # API apps
    path("api/organizations/", include("apps.organizations.urls")),
    path("api/users/", include("apps.users.urls")),
    path("api/documents/", include("apps.documents.urls")),
    # Chat endpoints as specified in the assignment
    path("api/document-chat/", DocumentChatView.as_view(), name="document-chat"),
    path(
        "api/documents/<int:document_id>/chat-history/",
        document_chat_history,
        name="document-chat-history",
    ),
    # OpenAPI schema & Swagger / ReDoc UI
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path(
        "api/docs/",
        SpectacularSwaggerView.as_view(url_name="schema"),
        name="swagger-ui",
    ),
    path(
        "api/redoc/",
        SpectacularRedocView.as_view(url_name="schema"),
        name="redoc",
    ),
]



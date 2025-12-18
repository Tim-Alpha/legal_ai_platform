from django.urls import path

from apps.chat.views import DocumentChatHistoryViewSet, DocumentChatView

document_chat_history = DocumentChatHistoryViewSet.as_view({"get": "list"})

urlpatterns = [
    path("document-chat/", DocumentChatView.as_view(), name="document-chat"),
    path(
        "documents/<int:document_id>/chat-history/",
        document_chat_history,
        name="document-chat-history",
    ),
]




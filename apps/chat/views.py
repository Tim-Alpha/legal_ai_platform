from drf_spectacular.utils import extend_schema, extend_schema_view
from rest_framework import status, views, viewsets
from rest_framework.response import Response

from apps.chat.models import DocumentChat
from apps.chat.permissions import DocumentChatPermissions
from apps.chat.serializers import DocumentChatCreateSerializer, DocumentChatSerializer
from apps.chat.services import create_document_chat
from apps.common.permissions import get_membership
from apps.documents.models import Document
from apps.documents.selectors import documents_for_org


@extend_schema(
    summary="Chat with document",
    description="""
    Ask a question about a document. The AI will analyze the **latest version** of the document
    and return a response. The chat is stored with version information for audit purposes.
    
    **Admin/Lawyer only.** Viewers cannot query AI.
    
    The system automatically uses the latest document version, sends the full document text
    (no chunking) to the AI service, and stores the conversation with version tracking.
    """,
    tags=["Chat"],
    request=DocumentChatCreateSerializer,
    responses={
        201: DocumentChatSerializer,
        403: {"description": "Forbidden - Viewer role cannot query AI"},
        404: {"description": "Document not found or belongs to another organization"},
    },
)
class DocumentChatView(views.APIView):
    """
    POST /api/document-chat/
    
    Chat endpoint that uses the latest version of a document.
    """

    permission_classes = [DocumentChatPermissions]

    def post(self, request, *args, **kwargs):
        serializer = DocumentChatCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        membership = get_membership(request.user)
        assert membership is not None

        org_docs = documents_for_org(membership.organization)
        try:
            document = org_docs.get(id=serializer.validated_data["document_id"])
        except Document.DoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)

        chat = create_document_chat(
            user=request.user,
            document=document,
            question=serializer.validated_data["question"],
        )
        output = DocumentChatSerializer(chat)
        return Response(output.data, status=status.HTTP_201_CREATED)


@extend_schema_view(
    list=extend_schema(
        summary="Get document chat history",
        description="""
        Retrieve the chat history for a specific document. Shows all questions and answers
        with version information, so you can see which document version was used for each query.
        
        Returns chats ordered by most recent first, with details about:
        - The user who asked the question
        - The document version used
        - The question and AI response
        - Timestamps
        """,
        tags=["Chat"],
    ),
)
class DocumentChatHistoryViewSet(viewsets.ReadOnlyModelViewSet):
    """
    GET /api/chat/documents/{document_id}/chat-history/
    """

    serializer_class = DocumentChatSerializer
    permission_classes = [DocumentChatPermissions]

    def get_queryset(self):
        membership = get_membership(self.request.user)
        if not membership:
            return DocumentChat.objects.none()
        qs = DocumentChat.objects.filter(organization=membership.organization)
        document_id = self.kwargs.get("document_id")
        if document_id is not None:
            qs = qs.filter(document_id=document_id)
        return qs



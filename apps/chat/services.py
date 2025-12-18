from apps.audit.models import AuditActionTypes
from apps.audit.services import record_audit_event
from apps.chat.ai_client import ai_client
from apps.chat.models import DocumentChat
from apps.documents.models import Document, DocumentVersion


def create_document_chat(*, user, document: Document, question: str) -> DocumentChat:
    latest_version: DocumentVersion | None = document.latest_version
    if latest_version is None:
        raise ValueError("Document has no versions.")

    response = ai_client.ask_document_question(
        document_text=latest_version.full_text,
        question=question,
    )

    chat = DocumentChat.objects.create(
        organization=document.organization,
        user=user,
        document=document,
        document_version=latest_version,
        question=question,
        response=response,
    )

    record_audit_event(
        actor=user,
        organization=document.organization,
        action_type=AuditActionTypes.AI_QUERY,
        target_object=f"document:{document.id}",
        metadata={
            "chat_id": chat.id,
            "document_version_id": latest_version.id,
        },
    )

    return chat



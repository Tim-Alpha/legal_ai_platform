from apps.audit.models import AuditActionTypes, AuditLog
from apps.common.models import Organization


def record_audit_event(
    *,
    actor,
    organization: Organization,
    action_type: AuditActionTypes,
    target_object: str,
    metadata: dict | None = None,
) -> AuditLog:
    return AuditLog.objects.create(
        actor=actor,
        organization=organization,
        action_type=action_type,
        target_object=target_object,
        metadata=metadata or {},
    )



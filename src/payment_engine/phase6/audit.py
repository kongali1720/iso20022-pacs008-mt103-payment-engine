"""Append-only in-memory audit event collection for simulation."""
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from uuid import uuid4
@dataclass(frozen=True)
class AuditEvent:
    event_id: str
    transaction_id: str
    event_type: str
    timestamp: str
    details: dict
    def to_dict(self): return asdict(self)
class AuditTrail:
    def __init__(self): self._events = []
    def record(self, transaction_id, event_type, details=None):
        event = AuditEvent(str(uuid4()), str(transaction_id), str(event_type), datetime.now(timezone.utc).isoformat(), dict(details or {}))
        self._events.append(event)
        return event
    def events(self, transaction_id=None):
        selected = self._events if transaction_id is None else [e for e in self._events if e.transaction_id == str(transaction_id)]
        return [e.to_dict() for e in selected]

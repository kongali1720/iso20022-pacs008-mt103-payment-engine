"""Phase 6 normalized record. Synthetic research schema, not a banking standard."""
from dataclasses import asdict, dataclass
from decimal import Decimal
from typing import Optional

@dataclass
class NormalizedRecord:
    source_format: str
    message_type: Optional[str] = None
    message_id: Optional[str] = None
    transaction_id: Optional[str] = None
    end_to_end_id: Optional[str] = None
    amount: Optional[str] = None
    currency: Optional[str] = None
    debtor_name: Optional[str] = None
    creditor_name: Optional[str] = None
    reference: Optional[str] = None
    status: str = 'RECEIVED'
    def to_dict(self):
        return asdict(self)
    def amount_decimal(self):
        return Decimal(self.amount) if self.amount is not None else None

from dataclasses import asdict, dataclass
from decimal import Decimal
from typing import Optional
import json


@dataclass
class CanonicalTransaction:
    transaction_id: str
    source_format: str
    amount: Optional[Decimal] = None
    currency: Optional[str] = None
    debtor_name: Optional[str] = None
    creditor_name: Optional[str] = None
    reference: Optional[str] = None
    status: str = "RECEIVED"

    def to_dict(self):
        data = asdict(self)
        if self.amount is not None:
            data["amount"] = str(self.amount)
        return data

    def to_json(self, indent=2):
        return json.dumps(self.to_dict(), indent=indent, sort_keys=True)

"""Extensible validation with explicit severity and stable rule identifiers."""
from dataclasses import asdict, dataclass
from decimal import Decimal, InvalidOperation
import re
@dataclass(frozen=True)
class ValidationIssue:
    rule_id: str
    severity: str
    message: str
    field: str = ''
    def to_dict(self):
        return asdict(self)
def validate_record(record):
    get = (record.get if isinstance(record, dict) else lambda key, default=None: getattr(record, key, default))
    issues = []
    def add(rule, message, field=''):
        issues.append(ValidationIssue(rule, 'ERROR', message, field))
    if not str(get('source_format', '')).strip(): add('P6-001', 'source_format is required', 'source_format')
    amount = get('amount')
    if amount is None or str(amount).strip() == '': add('P6-002', 'amount is required', 'amount')
    else:
        try:
            parsed = Decimal(str(amount))
            if not parsed.is_finite(): add('P6-003', 'amount must be finite', 'amount')
            elif parsed <= 0: add('P6-004', 'amount must be greater than zero', 'amount')
        except (InvalidOperation, ValueError, TypeError): add('P6-005', 'amount must be decimal', 'amount')
    currency = get('currency')
    if currency is None or not re.fullmatch(r'[A-Z]{3}', str(currency)): add('P6-006', 'currency must be a 3-letter uppercase code', 'currency')
    status = get('status', 'RECEIVED')
    if status not in {'RECEIVED','PARSED','VALIDATED','REJECTED','PROCESSING','COMPLETED','FAILED'}:
        add('P6-007', 'unsupported status', 'status')
    return issues

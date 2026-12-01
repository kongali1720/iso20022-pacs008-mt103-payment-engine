from decimal import Decimal, InvalidOperation
import re

from payment_engine.models import CanonicalTransaction


SUPPORTED_FORMATS = {"PACS008", "MT103", "UNKNOWN"}


def validate_transaction(tx: CanonicalTransaction):
    errors = []

    if not tx.transaction_id or not tx.transaction_id.strip():
        errors.append("transaction_id is required")

    if tx.source_format not in SUPPORTED_FORMATS:
        errors.append("source_format is unsupported")

    if tx.amount is not None:
        try:
            amount = Decimal(str(tx.amount))
            if not amount.is_finite():
                errors.append("amount must be finite")
            elif amount <= 0:
                errors.append("amount must be greater than zero")
        except (InvalidOperation, ValueError, TypeError):
            errors.append("amount must be a valid decimal")

    if tx.currency is not None:
        if not re.fullmatch(r"[A-Z]{3}", tx.currency):
            errors.append("currency must be a 3-letter uppercase code")

    if tx.status not in {
        "RECEIVED",
        "PARSED",
        "VALIDATED",
        "REJECTED",
    }:
        errors.append("status is unsupported")

    return errors

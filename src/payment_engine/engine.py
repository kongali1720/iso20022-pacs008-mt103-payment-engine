"""
Synthetic ISO20022 PACS.008 and MT103 message parser.

This module is intended for:
- message engineering research
- synthetic message parsing
- field normalization
- basic validation
- educational transaction analysis

It does NOT execute payments, connect to banks, authenticate messages,
verify funds, or establish settlement.
"""

from __future__ import annotations

import json
import re
import xml.etree.ElementTree as ET

from dataclasses import asdict, dataclass
from decimal import Decimal, InvalidOperation
from typing import Optional


@dataclass
class PaymentTransaction:
    source_format: str
    message_type: str
    message_id: Optional[str] = None
    transaction_id: Optional[str] = None
    end_to_end_id: Optional[str] = None
    amount: Optional[str] = None
    currency: Optional[str] = None
    debtor_name: Optional[str] = None
    creditor_name: Optional[str] = None

    def to_dict(self) -> dict:
        return asdict(self)

    def to_json(self, indent: int = 2) -> str:
        return json.dumps(self.to_dict(), indent=indent)

    def validate(self) -> list[str]:
        return validate_transaction(self)


def _local_name(tag: str) -> str:
    """Remove XML namespace from a tag."""
    return tag.rsplit("}", 1)[-1]


def _find_text(root: ET.Element, names: set[str]) -> Optional[str]:
    for node in root.iter():
        if _local_name(node.tag) in names:
            value = (node.text or "").strip()
            if value:
                return value
    return None


def _find_amount_node(root: ET.Element) -> Optional[ET.Element]:
    # Support common ISO 20022 settlement/instructed amount tags.
    supported_tags = {"InstdAmt", "IntrBkSttlmAmt"}

    for node in root.iter():
        if _local_name(node.tag) in supported_tags:
            return node

    return None


def _find_party_name(root: ET.Element, party_tag: str) -> Optional[str]:
    for party in root.iter():
        if _local_name(party.tag) == party_tag:
            for node in party.iter():
                if _local_name(node.tag) == "Nm":
                    value = (node.text or "").strip()
                    if value:
                        return value
    return None


def parse_pacs008(xml_content: str) -> PaymentTransaction:
    """
    Parse a synthetic PACS.008-style XML message.

    Supports common ISO 20022 XML local names and namespace-qualified XML.
    """
    try:
        root = ET.fromstring(xml_content)
    except ET.ParseError as exc:
        raise ValueError(f"Invalid XML input: {exc}") from exc

    amount_node = _find_amount_node(root)

    amount = None
    currency = None

    if amount_node is not None:
        raw_amount = (amount_node.text or "").strip()
        if raw_amount:
            amount = raw_amount

        currency = amount_node.attrib.get("Ccy")

    transaction = PaymentTransaction(
        source_format="XML",
        message_type="PACS.008",
        message_id=_find_text(root, {"MsgId"}),
        transaction_id=_find_text(root, {"TxId"}),
        end_to_end_id=_find_text(root, {"EndToEndId"}),
        amount=amount,
        currency=currency,
        debtor_name=_find_party_name(root, "Dbtr"),
        creditor_name=_find_party_name(root, "Cdtr"),
    )

    return transaction


def _extract_mt103_field(text: str, field: str) -> Optional[str]:
    """
    Extract a single MT103 field value.
    Field value ends at the next SWIFT field marker.
    """
    pattern = rf"(?m)^:{re.escape(field)}:(.*?)(?=^:[0-9A-Z]{{2,3}}:|\Z)"
    match = re.search(pattern, text, flags=re.MULTILINE | re.DOTALL)

    if not match:
        return None

    value = match.group(1).strip()

    return value or None




def parse_mt103(message: str) -> PaymentTransaction:
    """Parse a synthetic MT103 text message."""

    message_id = _extract_mt103_field(message, "20")
    transaction_id = _extract_mt103_field(message, "21")

    amount = None
    currency = None

    field_32a = _extract_mt103_field(message, "32A")

    if field_32a:
        # Typical format:
        # YYMMDDCCYAMOUNT
        match = re.match(
            r"^\s*(\d{6})([A-Z]{3})([0-9,]+)\s*$",
            field_32a,
        )

        if match:
            currency = match.group(2)
            amount = match.group(3).replace(",", ".")

    debtor = _extract_mt103_field(message, "50K")
    if debtor is None:
        debtor = _extract_mt103_field(message, "50F")
    if debtor is None:
        debtor = _extract_mt103_field(message, "50A")

    creditor = _extract_mt103_field(message, "59")
    if creditor is None:
        creditor = _extract_mt103_field(message, "59A")
    if creditor is None:
        creditor = _extract_mt103_field(message, "59F")

    debtor_name = None
    creditor_name = None

    if debtor:
        lines = [line.strip() for line in debtor.splitlines() if line.strip()]
        if lines:
            debtor_name = lines[0] if not lines[0].startswith("/") else (
                lines[1] if len(lines) > 1 else lines[0]
            )

    if creditor:
        lines = [line.strip() for line in creditor.splitlines() if line.strip()]
        if lines:
            creditor_name = lines[0] if not lines[0].startswith("/") else (
                lines[1] if len(lines) > 1 else lines[0]
            )

    return PaymentTransaction(
        source_format="SWIFT_TEXT",
        message_type="MT103",
        message_id=message_id,
        transaction_id=transaction_id,
        end_to_end_id=None,
        amount=amount,
        currency=currency,
        debtor_name=debtor_name,
        creditor_name=creditor_name,
    )


def validate_transaction(transaction: PaymentTransaction) -> list[str]:
    """
    Basic validation of normalized synthetic transaction fields.

    These checks are not a complete ISO 20022 or SWIFT validation suite.
    """
    errors = []

    if not transaction.message_type:
        errors.append("message_type is required")

    if not transaction.amount:
        errors.append("amount is missing")
    else:
        try:
            amount = Decimal(transaction.amount)
            if amount <= 0:
                errors.append("amount must be greater than zero")
        except InvalidOperation:
            errors.append("amount is not a valid decimal")

    if not transaction.currency:
        errors.append("currency is missing")
    elif not re.fullmatch(r"[A-Z]{3}", transaction.currency):
        errors.append("currency must be a three-letter uppercase code")

    if transaction.message_type == "PACS.008":
        if not transaction.message_id:
            errors.append("PACS.008 MsgId is missing")
        if not transaction.transaction_id:
            errors.append("PACS.008 TxId is missing")

    if transaction.message_type == "MT103":
        if not transaction.message_id:
            errors.append("MT103 field 20 is missing")

    return errors


def normalize_transaction(transaction: PaymentTransaction) -> dict:
    """Return normalized fields plus validation status."""
    errors = validate_transaction(transaction)

    result = transaction.to_dict()
    result["validation"] = {
        "valid": len(errors) == 0,
        "errors": errors,
    }

    return result

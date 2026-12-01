from dataclasses import asdict, is_dataclass
from decimal import Decimal, InvalidOperation
from typing import Any

from payment_engine.models import CanonicalTransaction


class AdapterError(Exception):
    """Base adapter exception."""


class ParserUnavailableError(AdapterError):
    """No compatible Phase 1 parser function was found."""


class NormalizationError(AdapterError):
    """Parsed data could not be normalized."""


def _object_to_mapping(value: Any) -> dict:
    if isinstance(value, dict):
        return dict(value)

    if is_dataclass(value):
        return asdict(value)

    if hasattr(value, "to_dict") and callable(value.to_dict):
        result = value.to_dict()
        if isinstance(result, dict):
            return result

    if hasattr(value, "__dict__"):
        return {
            key: val
            for key, val in vars(value).items()
            if not key.startswith("_")
        }

    raise NormalizationError(
        f"Unsupported parser output type: {type(value).__name__}"
    )


def _first_value(data: dict, aliases: tuple):
    for key in aliases:
        value = data.get(key)
        if value is not None and value != "":
            return value
    return None


def _normalize_amount(value):
    if value is None:
        return None

    if isinstance(value, dict):
        value = _first_value(
            value,
            ("value", "amount", "instructed_amount", "settlement_amount"),
        )

    if value is None:
        return None

    text = str(value).strip()

    # Convert decimal comma when no decimal point exists.
    if "," in text and "." not in text:
        text = text.replace(",", ".")

    try:
        amount = Decimal(text)
    except (InvalidOperation, ValueError):
        raise NormalizationError(f"Invalid amount value: {value!r}")

    if not amount.is_finite():
        raise NormalizationError("Amount must be finite.")

    return amount


class BaseTransactionAdapter:
    source_format = "UNKNOWN"

    def __init__(self, parser):
        if not callable(parser):
            raise TypeError("parser must be callable")
        self.parser = parser

    def parse(self, raw_input) -> CanonicalTransaction:
        try:
            parsed = self.parser(raw_input)
        except Exception as exc:
            raise AdapterError(
                f"{self.source_format} parser failed: "
                f"{type(exc).__name__}: {exc}"
            ) from exc

        data = _object_to_mapping(parsed)

        amount_value = _first_value(
            data,
            (
                "amount",
                "instructed_amount",
                "settlement_amount",
                "interbank_settlement_amount",
                "IntrBkSttlmAmt",
                "InstdAmt",
            ),
        )

        currency_value = _first_value(
            data,
            (
                "currency",
                "ccy",
                "amount_currency",
            ),
        )

        if isinstance(amount_value, dict):
            nested_currency = _first_value(
                amount_value,
                ("currency", "ccy"),
            )
            if currency_value is None:
                currency_value = nested_currency

        amount = _normalize_amount(amount_value)

        transaction_id = _first_value(
            data,
            (
                "transaction_id",
                "tx_id",
                "message_id",
                "msg_id",
                "reference",
                "ref",
                "end_to_end_id",
                "endToEndId",
            ),
        )

        reference = _first_value(
            data,
            (
                "reference",
                "payment_reference",
                "end_to_end_id",
                "endToEndId",
                "transaction_id",
            ),
        )

        debtor_name = _first_value(
            data,
            (
                "debtor_name",
                "debtor",
                "sender",
                "ordering_customer",
                "from_name",
            ),
        )

        creditor_name = _first_value(
            data,
            (
                "creditor_name",
                "creditor",
                "beneficiary",
                "receiver",
                "to_name",
            ),
        )

        return CanonicalTransaction(
            transaction_id=str(transaction_id or "SYNTHETIC-UNKNOWN"),
            source_format=self.source_format,
            amount=amount,
            currency=str(currency_value).upper() if currency_value else None,
            debtor_name=str(debtor_name) if debtor_name else None,
            creditor_name=str(creditor_name) if creditor_name else None,
            reference=str(reference) if reference else None,
            status="PARSED",
        )

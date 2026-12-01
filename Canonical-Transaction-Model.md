# Canonical Transaction Model

## Purpose
The canonical model provides a common internal representation for parser output from supported synthetic message formats.

## Implemented model
The source defines `CanonicalTransaction` in `src/payment_engine/models/transaction.py` with these fields:

| Field | Type / default | Meaning |
|---|---|---|
| `transaction_id` | `str` | Internal transaction identifier; required by validation |
| `source_format` | `str` | Input format label (`PACS008`, `MT103`, or `UNKNOWN`) |
| `amount` | `Decimal` or `None` | Parsed amount |
| `currency` | `str` or `None` | Currency code |
| `debtor_name` | `str` or `None` | Extracted debtor / sender name |
| `creditor_name` | `str` or `None` | Extracted creditor / beneficiary name |
| `reference` | `str` or `None` | Optional reference value |
| `status` | `RECEIVED` | Model processing status |

`to_dict()` converts the dataclass to a dictionary and serializes `amount` as text when present. `to_json()` produces JSON with sorted keys.

## Status values
The validator currently accepts `RECEIVED`, `PARSED`, `VALIDATED`, and `REJECTED`. The pipeline sets `VALIDATED` after checks pass and `REJECTED` when validation fails.

## Normalization notes
Adapters convert parser outputs into the canonical model. This is a practical internal mapping, not a complete ISO 20022-to-MT equivalence specification. Optional values can remain unset when extraction does not find them.

## Limitations
The model is intentionally small. It is not a complete payment instruction schema, does not preserve all source fields, and does not establish payment execution, funds availability, or settlement.

## Related pages
- [Adapter Layer](Adapter-Layer)
- [Validation Rules](Validation-Rules)
- [Processing Pipeline](Processing-Pipeline)

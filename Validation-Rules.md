# Validation Rules

## Implemented checks
The validator in `src/payment_engine/validation/validators.py` checks:

| Field | Rule |
|---|---|
| `transaction_id` | Must be present and non-blank |
| `source_format` | Must be one of `PACS008`, `MT103`, `UNKNOWN` |
| `amount` | Required; must parse as a finite decimal and be greater than zero |
| `currency` | Required; must match three uppercase letters |
| `status` | Must be `RECEIVED`, `PARSED`, `VALIDATED`, or `REJECTED` |

## Validation result
The function returns a list of error strings. An empty list means the transaction passed these implemented checks. The processing pipeline uses this list to set `VALIDATED` or `REJECTED` status.

## What these checks do not mean
Passing this validator is not bank validation, message authentication, sanctions screening, account verification, funds availability, payment authorization, or settlement confirmation. These are basic local software checks only.

## Related pages
- [Error Handling](Error-Handling)
- [Canonical Transaction Model](Canonical-Transaction-Model)
- [Testing Strategy](Testing-Strategy)

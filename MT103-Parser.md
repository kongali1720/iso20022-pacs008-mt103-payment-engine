# MT103 Parser

## Entry point
`parse_mt103(message)` is implemented in `src/payment_engine/engine.py` and handles synthetic MT103-like text.

## Fields extracted
| MT field | Output |
|---|---|
| `20` | `message_id` |
| `21` | `transaction_id` |
| `32A` | Date is recognized as part of the pattern; currency and amount are extracted when the field matches the supported shape |
| `50K`, then `50F`, then `50A` | Candidate debtor / ordering customer data |
| `59`, then `59A`, then `59F` | Candidate creditor / beneficiary data |

For debtor and creditor names, the parser selects a first non-empty line, with a simple slash-line fallback.

## Amount pattern
The currently supported `32A` shape is six digits for date, three uppercase currency letters, and digits/commas for amount. The parser replaces comma with decimal point in the amount string.

## Limitations
This is a focused extractor, not a complete SWIFT FIN parser. It does not validate the complete message grammar, field options, block structure, BICs, UETRs, or network authenticity.

## Related pages
- [Parsers](Parsers)
- [PACS008 Parser](PACS008-Parser)
- [Testing Strategy](Testing-Strategy)

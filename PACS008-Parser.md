# PACS.008 Parser

## Entry point
`parse_pacs008(xml_content)` is implemented in `src/payment_engine/engine.py`.

## Input
A string containing XML. XML syntax errors are caught and re-raised as `ValueError` with an `Invalid XML input` message prefix.

## Extracted values
| XML local name / location | Output field |
|---|---|
| `MsgId` | `message_id` |
| `TxId` | `transaction_id` |
| `EndToEndId` | `end_to_end_id` |
| `InstdAmt` or `IntrBkSttlmAmt` text | `amount` |
| Amount tag `Ccy` attribute | `currency` |
| `Dbtr` descendant `Nm` | `debtor_name` |
| `Cdtr` descendant `Nm` | `creditor_name` |

Namespace-qualified XML tags are handled by reducing tag names to their local names.

## Test coverage visible in repository
Tests cover the synthetic fixture, a namespace-qualified XML example, malformed XML handling, basic validation, and adapter integration.

## Limitations
Tag discovery is broad and simple: the parser searches the XML tree for the first supported matching values. It is not schema-aware, does not validate message versions, and does not guarantee correctness for every PACS.008 variation.

## Related pages
- [Parsers](Parsers)
- [Validation Rules](Validation-Rules)

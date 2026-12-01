# Parsers

## Scope
The parser functions currently live in `src/payment_engine/engine.py`. They extract a limited set of fields from synthetic PACS.008-style XML and MT103 text samples.

## Supported entry points
| Function | Input | Extracted fields |
|---|---|---|
| `parse_pacs008(xml_content)` | XML string | `MsgId`, `TxId`, `EndToEndId`, supported amount tag, currency attribute, debtor and creditor names |
| `parse_mt103(message)` | MT103 text | Field `20`, field `21`, field `32A` amount/currency, selected ordering and beneficiary fields |

## Parsing approach
- XML parsing uses Python `xml.etree.ElementTree` and compares local tag names, allowing namespace-qualified tags.
- Amount extraction searches for `InstdAmt` or `IntrBkSttlmAmt`.
- Party name extraction searches for `Nm` under `Dbtr` and `Cdtr` nodes.
- MT103 parsing uses regular expressions to extract field values and stops at the next field marker.

## Known scope limitations
This is not a complete ISO 20022 or SWIFT parser. It does not perform schema validation, implement all message variants, or guarantee full field coverage. Extraction is heuristic and based on supported tag and field patterns.

## Related pages
- [PACS008 Parser](PACS008-Parser)
- [MT103 Parser](MT103-Parser)
- [Parser Contracts](Parser-Contracts)

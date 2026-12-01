# MT103 Parser

## Core engine entry point
The legacy/core `parse_mt103(message)` entry point is implemented in `src/payment_engine/engine.py` and handles synthetic MT103-like text.

## Phase 6 parser helpers
The Phase 6 module is implemented in `src/payment_engine/phase6/mt103.py` and exposes:

| Function | Purpose |
|---|---|
| `parse_mt103_fields(text)` | Extract field blocks into a tag-to-values mapping |
| `first_field(fields, *tags)` | Return the first available value following caller-supplied tag priority |
| `parse_32a(value)` | Parse the supported synthetic 32A date/currency/amount shape |
| `parse_party_field(value)` | Conservatively split identifier/account line, candidate name, and non-empty lines |
| `parse_party_from_fields(fields, *tags)` | Apply tag priority and parse the selected party field |

## Party-field behavior
For a text party field, the Phase 6 helper:
- Keeps non-empty trimmed lines.
- Treats the first line beginning with `/` as an account or identifier line.
- Selects the first subsequent non-slash line as the candidate name.
- Returns all non-empty lines for inspection.
- Returns an empty structure for `None` and raises `TypeError` for non-text values.

This is conservative extraction, not full interpretation of party identifiers.

## Amount pattern
The supported synthetic `32A` shape is six digits for date, three uppercase currency letters, and digits/commas for amount. The parser checks the calendar date and finite decimal representation, and replaces comma with decimal point in the amount string.

## Limitations
These are focused extractors, not a complete SWIFT FIN parser. They do not validate the complete message grammar, field options, block structure, BICs, UETRs, or network authenticity. Party parsing does not validate national identifiers or party formats.

## Related pages
- [Parsers](Parsers)
- [PACS008 Parser](PACS008-Parser)
- [CLI Reference](CLI-Reference)
- [Testing Strategy](Testing-Strategy)

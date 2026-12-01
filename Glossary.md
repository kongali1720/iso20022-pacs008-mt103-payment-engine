# Glossary

| Term | Meaning in this project |
|---|---|
| ISO 20022 | Financial messaging standard family; this repository focuses on limited synthetic XML parsing |
| PACS.008 | Message label handled by the project's XML parser entry point |
| MT103 | Legacy SWIFT message label handled by the text parser entry point |
| Parser | Code that extracts selected fields from raw message text/XML |
| Adapter | Component that maps parser output into the canonical model |
| Canonical transaction | Internal normalized transaction dataclass used by adapters and pipeline |
| Validation | Local checks on normalized values; not bank or network verification |
| Synthetic fixture | Test input created for software testing and not a real transaction record |
| Pipeline | Processing wrapper that parses, checks the return contract, validates, and produces a result |
| `VALIDATED` | Local validation passed for the implemented checks |
| `REJECTED` | Local validation failed and the pipeline returned errors |
| Normalization | Conversion of extracted fields into canonical types and names |
| CLI | Command-line interface for running local processing on an input file |

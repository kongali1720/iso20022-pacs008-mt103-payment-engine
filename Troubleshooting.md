# Troubleshooting

## Input file not found
The CLI checks that `--input` points to an existing file and reports an argument error if it does not.

## Invalid XML
PACS.008 parser input must be well-formed XML. A parse failure is surfaced as `ValueError` with an `Invalid XML input` prefix.

## Unsupported format
The CLI accepts `PACS008` and `MT103`. Adapter discovery also expects one of those format labels.

## Parser unavailable
Discovery imports `payment_engine.engine` and searches configured parser function names. If no callable is found, it raises `ParserUnavailableError`.

## Validation failure
Inspect the `errors` list in the processing result. Common current checks include required transaction ID, supported source format, finite positive amount, three-letter uppercase currency, and supported status.

## Import issues
Ensure the package is available on the Python path. The README test command uses `PYTHONPATH=src`.

## Important
These troubleshooting notes cover the local synthetic engine only; they do not diagnose bank, SWIFT, payment, or settlement problems.

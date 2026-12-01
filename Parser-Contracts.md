# Parser Contracts

## Contract goal
Parser functions provide extracted message data. Adapters translate that output into `CanonicalTransaction`, and the processing pipeline validates the normalized transaction.

## Current parser output
The engine's parser functions return the `PaymentTransaction` dataclass defined in `engine.py`. Its fields include source format, message type, message ID, transaction ID, end-to-end ID, amount, currency, debtor name, and creditor name.

## Adapter contract
Adapters accept a callable parser. Parser output must be convertible to a mapping by the adapter's normalization helper (dictionary, dataclass, `to_dict()`, or public object attributes). Unsupported output types raise a normalization error.

## Canonical output
Adapters produce a `CanonicalTransaction` with normalized fields and status `PARSED`. The adapter may use a synthetic fallback transaction identifier when no candidate identifier is present; this fallback should not be mistaken for a source-provided reference.

## Pipeline contract
The pipeline expects the injected parser/adapter callable to return a `CanonicalTransaction`. A different return type is rejected with an explicit error result.

## Test evidence
`tests/test_engine.py` checks parser extraction. `tests/test_phase4_contract.py` checks parser-to-adapter field mapping and end-to-end processing of the provided synthetic fixtures.

## Related pages
- [Canonical Transaction Model](Canonical-Transaction-Model)
- [Adapter Layer](Adapter-Layer)
- [Testing Strategy](Testing-Strategy)

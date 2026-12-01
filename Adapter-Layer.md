# Adapter Layer

## Purpose
The adapter layer bridges parser-specific output into the engine's canonical transaction model.

## Implemented components
- `BaseTransactionAdapter` in `src/payment_engine/adapters/base.py`
- `PACS008Adapter` in `src/payment_engine/adapters/pacs008.py`
- `MT103Adapter` in `src/payment_engine/adapters/mt103.py`
- Parser discovery in `src/payment_engine/adapters/discovery.py`

## Normalization behavior
The base adapter converts supported parser output objects to a mapping, selects values through alias lists, normalizes numeric amounts to `Decimal`, uppercases currency, and constructs a `CanonicalTransaction` with status `PARSED`.

## Parser discovery
Discovery imports `payment_engine.engine` and checks configured candidate function names for each supported format. The current candidates include the engine's `parse_pacs008` and `parse_mt103` functions. The discovered callable is passed to the format-specific adapter.

## Error types
The adapter module defines `AdapterError`, `ParserUnavailableError`, and `NormalizationError`. Parser exceptions are wrapped as adapter errors; unsupported parser output or invalid amount normalization can raise normalization errors.

## Limitations
Alias-based normalization is intentionally flexible but can be ambiguous when parser output contains similarly named fields. It is not a standards-complete mapping layer.

## Related pages
- [Canonical Transaction Model](Canonical-Transaction-Model)
- [Parser Contracts](Parser-Contracts)
- [Processing Pipeline](Processing-Pipeline)

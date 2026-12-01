# Phase 3 Testing

Run the entire test suite:

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

Phase 3 tests cover:

- PACS.008 adapter mapping
- nested amount and currency mapping
- MT103 adapter mapping
- decimal-comma amount normalization
- parser exception normalization
- invalid amount handling
- PACS.008 adapter pipeline integration
- MT103 adapter pipeline integration
- rejected transaction propagation

Tests use synthetic inputs and injected parsers.

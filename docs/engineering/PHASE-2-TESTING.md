# Phase 2 Testing

Run all tests from the repository root:

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

Phase 2 coverage includes:

- canonical model serialization
- JSON serialization
- valid transaction validation
- zero/negative amount rejection
- currency format validation
- missing transaction ID rejection
- successful pipeline execution
- rejected pipeline execution
- parser exception handling

Tests use synthetic data only.

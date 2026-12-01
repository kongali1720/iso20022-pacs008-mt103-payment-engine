# Testing Strategy

## Test framework and fixtures
The inspected tests use Python's `unittest` and read sample files from `examples/pacs008` and `examples/mt103`. The project README also documents running pytest.

## Test categories
- Parser extraction for synthetic PACS.008 and MT103 fixtures
- XML namespace handling
- Invalid XML rejection
- Basic validation behavior, including missing fields and zero amount
- Parser-to-adapter normalization contracts
- End-to-end discovery, adapter, and pipeline processing
- Regression cases for rejected invalid amounts

## Test principle
Fixtures are synthetic. Tests assert extraction and local processing behavior only; they do not test external bank or payment-network behavior.

## Run tests
```bash
PYTHONPATH=src pytest -v
```

## Related pages
- [Test Coverage](Test-Coverage)
- [Parser Contracts](Parser-Contracts)
- [Validation Rules](Validation-Rules)

## Verified Project Test Command

Use the following command in the current environment to run the project test directory:

```bash
PYTHONPATH=src PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 python -m pytest tests -q
```

`PYTEST_DISABLE_PLUGIN_AUTOLOAD=1` avoids unrelated globally installed pytest plugin loading in this environment. The separately maintained Phase 6 hardening patch is not included in this test run.

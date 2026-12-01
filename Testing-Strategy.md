# Testing Strategy

## Test framework and fixtures
The project contains both `unittest.TestCase` tests and pytest-based tests. Pytest runs both styles and is the standard runner for the complete suite.

## Test categories
- Legacy parser and CLI behavior
- PACS.008 and MT103 synthetic fixture parsing
- XML namespace handling and malformed XML rejection
- MT103 field 32A parsing and party-field handling
- Basic and Phase 6 validation behavior
- Parser-to-adapter normalization contracts
- End-to-end discovery, adapter, and pipeline processing
- Phase 6 state, audit, mapping, and reporting helpers
- Phase 6 CLI input and error handling

## Test principle
Fixtures are synthetic. Tests assert extraction and local processing behavior only; they do not test external bank or payment-network behavior.

## Development dependencies
Install test dependencies with:

```bash
python -m pip install -r requirements-dev.txt
```

## Run the complete suite
```bash
PYTHONPATH=src PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 python -m pytest tests -q
```

The environment variable disables unrelated globally installed pytest plugin autoloading in some developer environments. GitHub Actions installs the dedicated development requirements in a clean runner.

## Verified project result
After Phase 6.1 was merged into `main`, the complete project test directory reported **92 passed** locally. This is a test count, not a line-coverage percentage.

## Related pages
- [Test Coverage](Test-Coverage)
- [Parser Contracts](Parser-Contracts)
- [Validation Rules](Validation-Rules)

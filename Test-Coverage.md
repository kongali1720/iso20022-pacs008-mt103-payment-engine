# Test Coverage

## Coverage evidence
The repository includes `tests/test_engine.py` and `tests/test_phase4_contract.py` in the inspected source snapshot.

| Area | Existing assertions include |
|---|---|
| PACS.008 parser | Message type, identifiers, amount, currency, party names |
| XML | Namespace-qualified tags and malformed XML |
| MT103 parser | Field 20/21, 32A amount/currency, debtor and creditor names |
| Validation | Valid sample and rejection of zero amount |
| Adapter contract | Canonical source format, transaction ID/reference, decimal amount, currency, parties |
| Pipeline | Successful validated fixture processing and rejected edge cases |

## Coverage limits
This list is a qualitative summary of assertions inspected, not a measured line/branch coverage report. No percentage is claimed here. The tests do not establish full standards conformance or production reliability.

## Suggested next coverage work
- Additional malformed and boundary inputs
- XML with missing or duplicate matching tags
- MT103 alternate field formats and multiline edge cases
- Adapter alias precedence and normalization errors
- Currency and decimal boundary cases
- CLI argument and exit-code tests

## Related pages
- [Testing Strategy](Testing-Strategy)
- [Roadmap](Roadmap)

## Phase 6 — Verified Test Run

- Phase 6 test file: `tests/test_phase6.py`
- Verified project test result: **66 passed (0.70 seconds)**
- Command used:


```bash
PYTHONPATH=src PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 python -m pytest tests -q
```

This is a passing test count, not a line-coverage percentage. This command targets the `tests/` directory and does not include the separate hardening-patch tests.

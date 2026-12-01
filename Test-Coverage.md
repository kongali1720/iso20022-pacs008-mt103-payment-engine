# Test Coverage

## Test inventory
The project test directory contains:

- `tests/test_cli.py`
- `tests/test_discovery.py`
- `tests/test_engine.py`
- `tests/test_phase2.py`
- `tests/test_phase3.py`
- `tests/test_phase4_contract.py`
- `tests/test_phase6.py`
- `tests/test_phase6_hardening.py`

## Coverage areas

| Area | Assertions include |
|---|---|
| Legacy CLI and discovery | Argument validation, parser discovery, JSON result behavior |
| PACS.008 parser | Message type, identifiers, amount, currency, party names |
| XML | Namespace-qualified tags, malformed XML, byte limits, rejected DTD/entity declarations |
| MT103 parser | Field extraction, 32A date/currency/amount, party field parsing and tag priority |
| Validation | Required values, decimal amount, currency, supported status |
| Adapter contract | Canonical source format, transaction ID/reference, decimal amount, currency, parties |
| Pipeline | Successful validated fixture processing and rejected edge cases |
| Phase 6 | Normalized schema, mapping matrix, state transitions, audit events, JSON reporting |
| Phase 6.1 | CLI input handling, malformed input behavior, XML limits, MT103 party extraction |

## Verified test run
After Phase 6.1 was merged into `main`, the complete project test directory reported:

- Local WSL run: **92 passed in 0.94 seconds**.
- GitHub Actions PR #12, Python 3.11: **92 passed in 0.14 seconds** in the coverage job.
- GitHub Actions coverage report: **91% line coverage** (`559` statements, `48` missed) for the `payment_engine` source package.

Command:

```bash
PYTHONPATH=src PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 python -m pytest tests -q
```

The CI coverage percentage is a measured line-coverage result for the configured `payment_engine` source scope. It is not a claim of branch coverage or standards conformance.

## Coverage limits
A quantitative coverage percentage should only be reported from a successful coverage run. The tests do not establish full ISO 20022 or SWIFT FIN standards conformance, production reliability, bank connectivity, funds availability, or payment execution.

## Suggested next coverage work
- Additional malformed and boundary inputs
- XML with missing or duplicate matching tags
- MT103 alternate field formats and multiline edge cases
- Adapter alias precedence and normalization errors
- Currency and decimal boundary cases
- More CLI error and output-path cases

## Related pages
- [Testing Strategy](Testing-Strategy)
- [Roadmap](Roadmap)

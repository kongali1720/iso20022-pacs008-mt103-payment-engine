# Development Workflow

## Environment
The core engine uses the Python standard library. Test and CI tooling is installed separately from runtime requirements.

## Setup
```bash
git clone https://github.com/kongali1720/iso20022-pacs008-mt103-payment-engine.git
cd iso20022-pacs008-mt103-payment-engine
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
```

## Test before submitting changes
```bash
PYTHONPATH=src PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 python -m pytest tests -q
```

This runs both the existing `unittest.TestCase` tests and pytest-based Phase 6 tests under the `tests/` directory.

## Suggested change sequence
1. Start from an up-to-date `main` branch and create a focused feature branch.
2. Make a focused change.
3. Add or update synthetic tests.
4. Run the complete test suite.
5. Run `git diff --check` and review the staged file list.
6. Review output and documentation for claims that exceed implemented behavior.
7. Commit and open a pull request.

## Documentation discipline
Label features as implemented, planned, or research. Do not describe local parser validation as proof of a real financial transaction.

## Related pages
- [CLI Reference](CLI-Reference)
- [Testing Strategy](Testing-Strategy)
- [Contributing](Contributing)

# Contributing

## Scope
Contributions should improve synthetic message parsing, normalization, validation, tests, documentation, or developer usability.

## Development setup
The core engine uses the Python standard library. Install the development test tools before running the complete suite:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
```

## Before submitting
- Use synthetic test data only.
- Keep changes focused and clearly scoped.
- Add tests for behavior changes.
- Run the complete test suite:

```bash
PYTHONPATH=src PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 python -m pytest tests -q
```

- Review `git diff --check` before committing.
- Update documentation to distinguish implementation from future plans.

## Data and security
Do not include real personal data, account identifiers, credentials, private keys, or production payment records in fixtures, logs, commits, or issues.

## Pull requests
Describe the change, its motivation, relevant tests, limitations, and any documentation impact. Avoid implying that this software executes payments or verifies funds.

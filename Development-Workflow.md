# Development Workflow

## Environment
The project is Python-based and the core engine relies on the standard library. The repository README describes a virtual environment workflow.

## Setup
```bash
git clone https://github.com/kongali1720/iso20022-pacs008-mt103-payment-engine.git
cd iso20022-pacs008-mt103-payment-engine
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Test before submitting changes
```bash
PYTHONPATH=src pytest -v
```

## Suggested change sequence
1. Make a focused change.
2. Add or update synthetic tests.
3. Run the test suite.
4. Review output and documentation for claims that exceed implemented behavior.
5. Commit with a concise description.

## Documentation discipline
Label features as implemented, planned, or research. Do not describe local parser validation as proof of a real financial transaction.

## Related pages
- [CLI Reference](CLI-Reference)
- [Testing Strategy](Testing-Strategy)
- [Contributing](Contributing)

# Phase 2 Architecture

## Objective

Introduce modular transaction processing components while preserving the
existing Phase 1 PACS.008 and MT103 parsing engine.

## Modules

- `models/transaction.py`: canonical normalized transaction model
- `core/exceptions.py`: engine exception hierarchy
- `core/pipeline.py`: parser-agnostic processing orchestration
- `validation/validators.py`: reusable validation rules

## Processing flow

```text
Raw Input
    |
Injected Parser
    |
CanonicalTransaction
    |
Validation Rules
    |
+--------------------+
| Valid             | Invalid
v                   v
VALIDATED           REJECTED
```

## Canonical Model

The normalized transaction currently contains:

- transaction ID
- source format
- amount
- currency
- debtor name
- creditor name
- reference
- processing status

## Pipeline Contract

Parser callable must return `CanonicalTransaction`.

The pipeline:

1. Calls the injected parser.
2. Checks parser output type.
3. Runs validation rules.
4. Returns structured `ProcessingResult`.
5. Assigns `VALIDATED` or `REJECTED` status.

## Scope and Safety

Synthetic research and software testing only.

This project does not:

- connect to financial institutions
- execute transfers
- authenticate payment instructions
- verify balances or funds availability
- establish that a document represents a real payment

# Phase 3 — Adapter Integration & Regression Framework

## Objectives

Integrate parser outputs into the Phase 2 canonical transaction model
and processing pipeline.

## Components

- `adapters/base.py`: parser result normalization
- `adapters/pacs008.py`: PACS.008 adapter
- `adapters/mt103.py`: MT103 adapter
- `adapters/discovery.py`: Phase 1 parser discovery
- `integration.py`: adapter + pipeline orchestration
- `cli.py`: synthetic file analysis CLI

## Flow

```text
Synthetic Input
      |
Phase 1 Parser
      |
Format Adapter
      |
CanonicalTransaction
      |
Phase 2 Processing Pipeline
      |
Validation
      |
ProcessingResult
```

## Canonical mapping

Supported aliases include transaction ID, message ID, reference,
amount, currency, debtor/sender and creditor/beneficiary.

The mapping is defensive and does not assert that a parsed message
represents a genuine payment.

## Parser discovery

The integration layer searches for known Phase 1 parser function names
in `payment_engine.engine`.

If no compatible parser function is found, it raises a
`ParserUnavailableError`.

## Scope

Synthetic fixtures and software research only.

No bank connectivity, funds verification, payment initiation,
settlement, or financial execution is provided.

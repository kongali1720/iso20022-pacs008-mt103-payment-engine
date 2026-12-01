# Phase 4 — Regression Testing & Parser Contracts

## Purpose

Verify compatibility between the Phase 1 parsers, Phase 3 adapters,
and Phase 2 canonical processing pipeline using repository fixtures.

## Parser contracts

### PACS.008

The test contract covers:

- message type
- message ID
- transaction ID
- end-to-end ID
- amount
- currency
- debtor name
- creditor name

### MT103

The test contract covers:

- message type
- field 20 message reference
- field 21 related reference
- field 32A amount/currency
- field 50K debtor name
- field 59 creditor name

## Adapter regression

Tests verify that parser output is mapped to the canonical transaction model
without changing the original Phase 1 parser contracts.

## Pipeline regression

Tests exercise the real parser discovery path:

Raw fixture -> Phase 1 parser -> Phase 3 adapter -> Phase 2 pipeline -> result

## Negative cases

- zero PACS.008 amount
- malformed MT103 field 32A amount

## Scope

Synthetic fixtures only. These tests do not validate real payment instructions,
bank authenticity, account balances, settlement, or funds availability.

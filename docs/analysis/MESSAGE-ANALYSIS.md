# Message Analysis

## Objectives

Analyze message structures and create an experimental parsing pipeline.

## Workflow

1. Detect the message format.
2. Parse the source structure.
3. Extract candidate fields.
4. Normalize the extracted values.
5. Validate basic consistency.
6. Generate a synthetic simulation result.

## Analysis Principles

- Preserve source context.
- Do not assume fields are equivalent across formats.
- Distinguish syntax from business semantics.
- Use synthetic values.
- Treat parser output as experimental.

## Candidate Data

- Message format
- Message reference
- Transaction reference
- Currency
- Amount
- Debtor
- Creditor
- Processing state
- Validation findings

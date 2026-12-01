# Message Scope

## Current Scope

- ISO 20022 XML structure research
- PACS message-family exploration
- Legacy MT103 structure analysis
- Synthetic message fixtures
- Parsing experiments
- Validation concepts
- Processing simulation

## XML Analysis

The sample XML demonstrates:

- Document root
- Group header
- Message ID
- Transaction ID
- End-to-end ID
- Amount
- Currency
- Debtor
- Creditor

## MT103 Analysis

The sample demonstrates legacy tagged-field concepts:

- :20: Transaction reference
- :23B: Bank operation code
- :32A: Value date, currency, amount
- :50K: Ordering customer
- :59: Beneficiary customer
- :70: Remittance information
- :71A: Charges

## Limitations

The initial implementation is a lightweight experimental parser. It is not a complete standards validator or production payment system.

Consult official message definitions and implementation guidelines for standards-related work.

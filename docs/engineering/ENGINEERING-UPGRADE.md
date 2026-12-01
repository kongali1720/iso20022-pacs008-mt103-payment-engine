# Engineering Upgrade

## Scope

This upgrade adds a synthetic payment-message parsing and normalization layer.

Supported inputs:

- PACS.008-style XML message
- MT103-style SWIFT text message

## Processing Pipeline

```text
Synthetic Input
      |
      v
Format Detection (caller-selected parser)
      |
      +---- PACS.008 XML Parser
      |
      +---- MT103 Text Parser
      |
      v
Normalized PaymentTransaction
      |
      v
Basic Validation
      |
      v
JSON Output
Normalized Fields
Field	Description
source_format	Input representation
message_type	PACS.008 or MT103
message_id	Message reference
transaction_id	Transaction reference
end_to_end_id	End-to-end reference where available
amount	Parsed amount
currency	Currency code
debtor_name	Synthetic debtor name
creditor_name	Synthetic creditor name

Validation
The basic validation layer checks:
- Message type
- Amount presence
- Decimal amount validity
- Amount greater than zero
- Currency presence
- Three-letter uppercase currency code
- Selected message identifiers
This is not a full ISO 20022 or SWIFT standards validation engine.
Security and Limitations
- All fixtures are synthetic.
- No bank connectivity.
- No payment execution.
- No authentication.
- No cryptographic message verification.
- No funds verification.
- No settlement verification.
- No sanctions screening.
- No production banking integration.
Use this repository for engineering research, education, parsing experiments,
and synthetic message analysis only.

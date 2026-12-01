# Security & Limitations

## Project boundary
The repository describes a synthetic financial-message engineering and analysis project. The inspected implementation parses sample message content, normalizes selected values, performs basic local validation, and returns processing results.

## Not implemented / not evidenced by the inspected source
- Bank connectivity or bank authentication
- SWIFT network connectivity or message delivery
- Payment execution or financial authorization
- Account ownership verification
- Funds availability or proof-of-funds checks
- Settlement confirmation or beneficiary credit verification
- Full ISO 20022 schema validation or full SWIFT FIN grammar validation

## Data hygiene
Use synthetic data in examples and tests. Do not commit real personal information, live account details, credentials, keys, or confidential payment records.

## Interpretation of statuses
`VALIDATED` means the local implemented validation rules passed. It must not be presented as a bank-approved, transmitted, settled, or paid transaction.

## Related pages
- [Validation Rules](Validation-Rules)
- [Error Handling](Error-Handling)
- [Troubleshooting](Troubleshooting)

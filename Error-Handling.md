# Error Handling

## Error paths
The current code exposes several failure paths:

| Area | Behavior |
|---|---|
| XML parser | Invalid XML is raised as `ValueError` with parser detail |
| Adapter parser call | Exceptions are wrapped in `AdapterError` |
| Parser discovery | Unsupported format or no matching callable raises an error |
| Normalization | Unsupported output types or malformed/non-finite amounts raise `NormalizationError` |
| Pipeline parse stage | Catches exceptions and returns `success=False`, no transaction, and a `parse_error` message |
| Pipeline contract | Non-`CanonicalTransaction` parser output returns a failure result |
| Validation | Validation errors return `success=False`, transaction status `REJECTED`, and an error list |

## Processing result
`ProcessingResult` contains `success`, optional `transaction`, and `errors`. `to_dict()` serializes those fields and includes the canonical transaction dictionary when one exists.

## Operational guidance
Treat error messages as local diagnostic output. Avoid placing sensitive production data in test fixtures or logs. The current repository does not describe a production log-management or alerting service.

## Related pages
- [Validation Rules](Validation-Rules)
- [Troubleshooting](Troubleshooting)

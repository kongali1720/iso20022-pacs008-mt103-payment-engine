# Processing Pipeline

## Purpose
Coordinates parsing and validation.

## Processing Steps
1. Receive source format and input.
2. Create adapter.
3. Initialize pipeline with parser.
4. Execute parsing.
5. Check parser output type.
6. Validate canonical transaction.
7. Produce processing result.

## Success
Successful parsing and validation result in VALIDATED status.

## Failure
Parser exceptions, unexpected parser output, or validation errors result in failure.

## Result
Contains success indicator, transaction data, and errors.

The pipeline does not execute financial transactions.

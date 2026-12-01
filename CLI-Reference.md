# CLI Reference

## Current command interface
The CLI in `src/payment_engine/cli.py` defines these required options:

| Option | Required | Values / purpose |
|---|---|---|
| `--format` | Yes | `PACS008` or `MT103` |
| `--input` | Yes | Path to synthetic XML or MT103 fixture |

## Behavior
1. Parse command-line arguments.
2. Check that the input path points to a file; otherwise argparse reports an error.
3. Read input as UTF-8 text.
4. Call `process_message(format, raw_input)`.
5. Print the result as indented JSON.
6. Return exit code `0` for successful processing and `2` when processing result is unsuccessful.

## Examples
```bash
PYTHONPATH=src python -m payment_engine.cli --format PACS008 --input examples/pacs008/sample-pacs008.xml
PYTHONPATH=src python -m payment_engine.cli --format MT103 --input examples/mt103/sample-mt103.txt
```

These examples use synthetic fixtures. Check the repository's current entry point and environment before running.

## Related pages
- [Processing Pipeline](Processing-Pipeline)
- [Development Workflow](Development-Workflow)

## Phase 6 CLI

Phase 6 includes its own CLI module at `src/payment_engine/phase6/cli.py`. It is separate from the legacy/core CLI at `src/payment_engine/cli.py`. Consult the Phase 6 CLI source for the exact available commands and arguments; do not assume the legacy CLI options are supported by Phase 6.

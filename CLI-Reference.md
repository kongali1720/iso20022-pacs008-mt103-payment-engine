# CLI Reference

The repository contains two separate command-line interfaces. Their options and behavior must not be conflated.

## Legacy/core CLI
The CLI in `src/payment_engine/cli.py` supports:

| Option | Required | Values / purpose |
|---|---|---|
| `--format` | Yes | `PACS008` or `MT103` |
| `--input` | Yes | Path to synthetic XML or MT103 fixture |

Examples:

```bash
PYTHONPATH=src python -m payment_engine.cli --format PACS008 --input examples/pacs008/sample-pacs008.xml
PYTHONPATH=src python -m payment_engine.cli --format MT103 --input examples/mt103/sample-mt103.txt
```

## Phase 6 CLI
The independent Phase 6 CLI is implemented in `src/payment_engine/phase6/cli.py`.

| Option | Required | Values / purpose |
|---|---|---|
| `--format` | Yes | `PACS008` or `MT103` |
| `--input` | Yes | Existing input file path |
| `--output` | No | Optional JSON report path |

Examples:

```bash
PYTHONPATH=src python -m payment_engine.phase6.cli --format PACS008 --input examples/pacs008/sample-pacs008.xml
PYTHONPATH=src python -m payment_engine.phase6.cli --format MT103 --input examples/mt103/sample-mt103.txt --output /tmp/mt103-report.json
```

## Phase 6 behavior
1. Validate that the input path exists.
2. Read the file as UTF-8.
3. Parse PACS.008 XML or extract MT103 fields.
4. For MT103, apply configured party-tag priority and candidate-name extraction.
5. Normalize extracted values into a Phase 6 record.
6. Run local validation and build a JSON report.
7. Optionally write the report to the requested output path.
8. Return `0` when no validation issues are present and `2` when issues or handled input errors occur.

These tools analyze local synthetic message inputs. They do not connect to banks or execute payments.

## Related pages
- [Processing Pipeline](Processing-Pipeline)
- [MT103 Parser](MT103-Parser)
- [Development Workflow](Development-Workflow)

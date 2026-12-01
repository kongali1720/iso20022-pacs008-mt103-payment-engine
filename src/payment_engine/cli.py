import argparse
import json
from pathlib import Path

from payment_engine.integration import process_message


def main():
    parser = argparse.ArgumentParser(
        description="Synthetic ISO 20022 / MT103 analyzer"
    )

    parser.add_argument(
        "--format",
        required=True,
        choices=("PACS008", "MT103"),
        help="Synthetic message format",
    )

    parser.add_argument(
        "--input",
        required=True,
        help="Path to synthetic XML or MT103 fixture",
    )

    args = parser.parse_args()

    path = Path(args.input)

    if not path.is_file():
        parser.error(f"Input file not found: {path}")

    raw_input = path.read_text(encoding="utf-8")

    result = process_message(args.format, raw_input)

    print(json.dumps(result.to_dict(), indent=2, default=str))

    return 0 if result.success else 2


if __name__ == "__main__":
    raise SystemExit(main())

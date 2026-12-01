"""Synthetic ISO XML and legacy MT103 message parser."""

import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


def detect_format(content: str) -> str:
    text = content.lstrip()

    if text.startswith("<?xml") or text.startswith("<Document"):
        return "ISO20022_XML"

    if "{1:" in content or ":20:" in content:
        return "MT103"

    return "UNKNOWN"


def parse_xml(content: str) -> dict:
    root = ET.fromstring(content)

    def get_text(tag):
        node = root.find(f".//{tag}")
        return node.text.strip() if node is not None and node.text else None

    amount_node = root.find(".//IntrBkSttlmAmt")

    return {
        "format": "ISO20022_XML",
        "message_id": get_text("MsgId"),
        "transaction_id": get_text("TxId"),
        "end_to_end_id": get_text("EndToEndId"),
        "amount": amount_node.text.strip() if amount_node is not None and amount_node.text else None,
        "currency": amount_node.attrib.get("Ccy") if amount_node is not None else None,
        "status": "PARSED",
    }


def parse_mt103(content: str) -> dict:
    fields = {}
    current_tag = None

    for line in content.splitlines():
        if line.startswith(":") and len(line) >= 4:
            parts = line.split(":", 2)

            if len(parts) == 3:
                current_tag = parts[1]
                fields[current_tag] = parts[2].strip()
        elif current_tag and line.strip() and line.strip() != "-}":
            fields[current_tag] += " " + line.strip()

    amount_field = fields.get("32A", "")
    currency = None
    amount = None

    if len(amount_field) >= 10:
        currency = amount_field[6:9]
        amount = amount_field[9:].replace(",", ".")

    return {
        "format": "MT103",
        "message_id": fields.get("20"),
        "currency": currency,
        "amount": amount,
        "debtor": fields.get("50K"),
        "creditor": fields.get("59"),
        "fields": fields,
        "status": "PARSED",
    }


def process_message(content: str) -> dict:
    message_format = detect_format(content)

    if message_format == "ISO20022_XML":
        result = parse_xml(content)
    elif message_format == "MT103":
        result = parse_mt103(content)
    else:
        return {
            "format": "UNKNOWN",
            "status": "REJECTED",
            "reason": "Unsupported input format",
        }

    findings = []

    if not result.get("message_id"):
        findings.append("Missing message reference")

    if not result.get("currency"):
        findings.append("Currency not extracted")

    if not result.get("amount"):
        findings.append("Amount not extracted")

    passed = not findings

    result["validation"] = {
        "passed": passed,
        "findings": findings,
    }

    result["simulation"] = {
        "state": "SIMULATED" if passed else "VALIDATION_FAILED",
        "real_transaction": False,
        "funds_verified": False,
        "payment_executed": False,
    }

    return result


def main():
    if len(sys.argv) < 2:
        print("Usage: python -m payment_engine.engine <message-file>")
        sys.exit(2)

    file_path = Path(sys.argv[1])

    if not file_path.exists():
        print(f"File not found: {file_path}")
        sys.exit(1)

    result = process_message(file_path.read_text(encoding="utf-8"))
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()

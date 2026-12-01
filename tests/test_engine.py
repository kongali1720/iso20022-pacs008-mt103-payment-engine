from pathlib import Path

from payment_engine.engine import detect_format, process_message

ROOT = Path(__file__).resolve().parents[1]


def test_detect_xml():
    content = (ROOT / "examples/pacs008/sample-pacs008.xml").read_text()
    assert detect_format(content) == "ISO20022_XML"


def test_detect_mt103():
    content = (ROOT / "examples/mt103/sample-mt103.txt").read_text()
    assert detect_format(content) == "MT103"


def test_xml_processing():
    content = (ROOT / "examples/pacs008/sample-pacs008.xml").read_text()
    result = process_message(content)

    assert result["format"] == "ISO20022_XML"
    assert result["currency"] == "USD"
    assert result["simulation"]["payment_executed"] is False


def test_mt_processing():
    content = (ROOT / "examples/mt103/sample-mt103.txt").read_text()
    result = process_message(content)

    assert result["format"] == "MT103"
    assert result["currency"] == "USD"
    assert result["simulation"]["funds_verified"] is False

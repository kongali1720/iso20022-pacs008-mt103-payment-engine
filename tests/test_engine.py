import unittest
from pathlib import Path

from payment_engine import (
    parse_pacs008,
    parse_mt103,
    validate_transaction,
)
from payment_engine.engine import normalize_transaction


ROOT = Path(__file__).resolve().parents[1]


class TestPACS008Parser(unittest.TestCase):

    def test_parse_synthetic_pacs008(self):
        xml_path = ROOT / "examples/pacs008/sample-pacs008.xml"
        xml = xml_path.read_text(encoding="utf-8")

        tx = parse_pacs008(xml)

        self.assertEqual(tx.message_type, "PACS.008")
        self.assertEqual(tx.message_id, "KONGALI1720-PACS008-DEMO-001")
        self.assertEqual(tx.transaction_id, "DEMO-TX-001")
        self.assertEqual(tx.end_to_end_id, "DEMO-E2E-001")
        self.assertEqual(tx.amount, "1250.00")
        self.assertEqual(tx.currency, "USD")
        self.assertEqual(tx.debtor_name, "SYNTHETIC DEBTOR LTD")
        self.assertEqual(tx.creditor_name, "SYNTHETIC CREDITOR LTD")

    def test_xml_namespace_support(self):
        xml = """
        <Document xmlns="urn:test">
          <MsgId>TEST-MSG</MsgId>
          <TxId>TEST-TX</TxId>
          <EndToEndId>TEST-E2E</EndToEndId>
          <InstdAmt Ccy="EUR">10.50</InstdAmt>
          <Dbtr><Nm>Debtor Test</Nm></Dbtr>
          <Cdtr><Nm>Creditor Test</Nm></Cdtr>
        </Document>
        """

        tx = parse_pacs008(xml)

        self.assertEqual(tx.currency, "EUR")
        self.assertEqual(tx.amount, "10.50")
        self.assertEqual(tx.debtor_name, "Debtor Test")
        self.assertEqual(tx.creditor_name, "Creditor Test")

    def test_invalid_xml_raises_error(self):
        with self.assertRaises(ValueError):
            parse_pacs008("<invalid")


class TestMT103Parser(unittest.TestCase):

    def test_parse_synthetic_mt103(self):
        message_path = ROOT / "examples/mt103/sample-mt103.txt"
        message = message_path.read_text(encoding="utf-8")

        tx = parse_mt103(message)

        self.assertEqual(tx.message_type, "MT103")
        self.assertEqual(tx.message_id, "KONGALI-DEMO-001")
        self.assertEqual(tx.transaction_id, "DEMO-RELATED-001")
        self.assertEqual(tx.currency, "USD")
        self.assertEqual(tx.amount, "1250.00")
        self.assertEqual(tx.debtor_name, "SYNTHETIC DEBTOR LTD")
        self.assertEqual(tx.creditor_name, "SYNTHETIC CREDITOR LTD")


class TestValidation(unittest.TestCase):

    def test_valid_pacs008(self):
        xml = """
        <Document>
          <MsgId>MSG-1</MsgId>
          <TxId>TX-1</TxId>
          <EndToEndId>E2E-1</EndToEndId>
          <InstdAmt Ccy="USD">100.00</InstdAmt>
        </Document>
        """

        tx = parse_pacs008(xml)

        self.assertEqual(validate_transaction(tx), [])

    def test_missing_fields_detected(self):
        xml = """
        <Document>
          <MsgId>MSG-1</MsgId>
          <TxId>TX-1</TxId>
          <InstdAmt Ccy="USD">0</InstdAmt>
        </Document>
        """

        tx = parse_pacs008(xml)
        errors = validate_transaction(tx)

        self.assertTrue(errors)
        self.assertIn("amount must be greater than zero", errors)

    def test_normalized_json_validation(self):
        xml = """
        <Document>
          <MsgId>MSG-1</MsgId>
          <TxId>TX-1</TxId>
          <InstdAmt Ccy="USD">50.00</InstdAmt>
        </Document>
        """

        tx = parse_pacs008(xml)
        normalized = normalize_transaction(tx)

        self.assertIn("validation", normalized)
        self.assertTrue(normalized["validation"]["valid"])


if __name__ == "__main__":
    unittest.main()

import unittest
from decimal import Decimal
from pathlib import Path

from payment_engine.engine import parse_pacs008, parse_mt103
from payment_engine.adapters import PACS008Adapter, MT103Adapter
from payment_engine.integration import process_message
from payment_engine.core.pipeline import ProcessingPipeline


ROOT = Path(__file__).resolve().parents[1]
PACS_FIXTURE = ROOT / "examples/pacs008/sample-pacs008.xml"
MT103_FIXTURE = ROOT / "examples/mt103/sample-mt103.txt"


def read_fixture(path):
    return path.read_text(encoding="utf-8")


class TestRealParserContracts(unittest.TestCase):
    def test_real_pacs008_parser_contract(self):
        raw = read_fixture(PACS_FIXTURE)
        parsed = parse_pacs008(raw)

        self.assertEqual(parsed.message_type, "PACS.008")
        self.assertEqual(parsed.message_id, "KONGALI1720-PACS008-DEMO-001")
        self.assertEqual(parsed.transaction_id, "DEMO-TX-001")
        self.assertEqual(parsed.end_to_end_id, "DEMO-E2E-001")
        self.assertEqual(parsed.amount, "1250.00")
        self.assertEqual(parsed.currency, "USD")
        self.assertEqual(parsed.debtor_name, "SYNTHETIC DEBTOR LTD")
        self.assertEqual(parsed.creditor_name, "SYNTHETIC CREDITOR LTD")

    def test_real_mt103_parser_contract(self):
        raw = read_fixture(MT103_FIXTURE)
        parsed = parse_mt103(raw)

        self.assertEqual(parsed.message_type, "MT103")
        self.assertEqual(parsed.message_id, "KONGALI-DEMO-001")
        self.assertEqual(parsed.transaction_id, "DEMO-RELATED-001")
        self.assertEqual(parsed.amount, "1250.00")
        self.assertEqual(parsed.currency, "USD")
        self.assertEqual(parsed.debtor_name, "SYNTHETIC DEBTOR LTD")
        self.assertEqual(parsed.creditor_name, "SYNTHETIC CREDITOR LTD")


class TestRealParserAdapterRegression(unittest.TestCase):
    def test_pacs008_real_parser_to_canonical_model(self):
        raw = read_fixture(PACS_FIXTURE)
        tx = PACS008Adapter(parse_pacs008).parse(raw)

        self.assertEqual(tx.source_format, "PACS008")
        self.assertEqual(tx.transaction_id, "DEMO-TX-001")
        self.assertEqual(tx.reference, "DEMO-E2E-001")
        self.assertEqual(tx.amount, Decimal("1250.00"))
        self.assertEqual(tx.currency, "USD")
        self.assertEqual(tx.debtor_name, "SYNTHETIC DEBTOR LTD")
        self.assertEqual(tx.creditor_name, "SYNTHETIC CREDITOR LTD")

    def test_mt103_real_parser_to_canonical_model(self):
        raw = read_fixture(MT103_FIXTURE)
        tx = MT103Adapter(parse_mt103).parse(raw)

        self.assertEqual(tx.source_format, "MT103")
        self.assertEqual(tx.transaction_id, "DEMO-RELATED-001")
        self.assertEqual(tx.reference, "DEMO-RELATED-001")
        self.assertEqual(tx.amount, Decimal("1250.00"))
        self.assertEqual(tx.currency, "USD")
        self.assertEqual(tx.debtor_name, "SYNTHETIC DEBTOR LTD")
        self.assertEqual(tx.creditor_name, "SYNTHETIC CREDITOR LTD")


class TestEndToEndRegression(unittest.TestCase):
    def test_pacs008_discovery_adapter_pipeline(self):
        raw = read_fixture(PACS_FIXTURE)

        result = process_message("PACS008", raw)

        self.assertTrue(result.success, result.errors)
        self.assertEqual(result.transaction.status, "VALIDATED")
        self.assertEqual(result.transaction.amount, Decimal("1250.00"))
        self.assertEqual(result.transaction.currency, "USD")

    def test_mt103_discovery_adapter_pipeline(self):
        raw = read_fixture(MT103_FIXTURE)

        result = process_message("MT103", raw)

        self.assertTrue(result.success, result.errors)
        self.assertEqual(result.transaction.status, "VALIDATED")
        self.assertEqual(result.transaction.amount, Decimal("1250.00"))
        self.assertEqual(result.transaction.currency, "USD")


class TestRegressionEdgeCases(unittest.TestCase):
    def test_pacs008_zero_amount_is_rejected_by_pipeline(self):
        raw = read_fixture(PACS_FIXTURE)
        modified = raw.replace(
            ">1250.00<",
            ">0.00<",
        )

        result = ProcessingPipeline(
            PACS008Adapter(parse_pacs008).parse
        ).process(modified)

        self.assertFalse(result.success)
        self.assertEqual(result.transaction.status, "REJECTED")
        self.assertTrue(result.errors)

    def test_mt103_malformed_amount_is_rejected(self):
        raw = read_fixture(MT103_FIXTURE)

        # Exact field observed in the fixture:
        # :32A:261202USD1250,00
        modified = raw.replace(
            ":32A:261202USD1250,00",
            ":32A:261202USDINVALID",
            1,
        )

        self.assertNotEqual(raw, modified, "Fixture mutation failed")
        self.assertIn(":32A:261202USDINVALID", modified)

        result = ProcessingPipeline(
            MT103Adapter(parse_mt103).parse
        ).process(modified)

        self.assertFalse(result.success)
        self.assertEqual(result.transaction.status, "REJECTED")
        self.assertTrue(result.errors)


if __name__ == "__main__":
    unittest.main()

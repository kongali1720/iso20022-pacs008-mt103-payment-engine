import unittest
from decimal import Decimal

from payment_engine.adapters import PACS008Adapter, MT103Adapter
from payment_engine.adapters.base import AdapterError, NormalizationError
from payment_engine.core.pipeline import ProcessingPipeline
from payment_engine.models import CanonicalTransaction


class TestPACS008Adapter(unittest.TestCase):
    def test_normalizes_parser_dictionary(self):
        def fake_parser(_):
            return {
                "transaction_id": "PACS-TEST-001",
                "amount": "1250.00",
                "currency": "USD",
                "debtor_name": "SYNTHETIC DEBTOR",
                "creditor_name": "SYNTHETIC CREDITOR",
                "reference": "REF-001",
            }

        tx = PACS008Adapter(fake_parser).parse("synthetic-xml")

        self.assertIsInstance(tx, CanonicalTransaction)
        self.assertEqual(tx.source_format, "PACS008")
        self.assertEqual(tx.transaction_id, "PACS-TEST-001")
        self.assertEqual(tx.amount, Decimal("1250.00"))
        self.assertEqual(tx.currency, "USD")
        self.assertEqual(tx.debtor_name, "SYNTHETIC DEBTOR")
        self.assertEqual(tx.creditor_name, "SYNTHETIC CREDITOR")

    def test_normalizes_nested_amount(self):
        def fake_parser(_):
            return {
                "transaction_id": "PACS-TEST-002",
                "amount": {
                    "value": "300.50",
                    "currency": "EUR",
                },
            }

        tx = PACS008Adapter(fake_parser).parse("synthetic-xml")

        self.assertEqual(tx.amount, Decimal("300.50"))
        self.assertEqual(tx.currency, "EUR")


class TestMT103Adapter(unittest.TestCase):
    def test_normalizes_mt103_data(self):
        def fake_parser(_):
            return {
                "reference": "MT103-REF-001",
                "amount": "99,50",
                "currency": "EUR",
                "sender": "SYNTHETIC SENDER",
                "beneficiary": "SYNTHETIC BENEFICIARY",
            }

        tx = MT103Adapter(fake_parser).parse("synthetic-message")

        self.assertEqual(tx.source_format, "MT103")
        self.assertEqual(tx.transaction_id, "MT103-REF-001")
        self.assertEqual(tx.amount, Decimal("99.50"))
        self.assertEqual(tx.currency, "EUR")
        self.assertEqual(tx.debtor_name, "SYNTHETIC SENDER")
        self.assertEqual(tx.creditor_name, "SYNTHETIC BENEFICIARY")


class TestAdapterErrorHandling(unittest.TestCase):
    def test_parser_error_is_normalized(self):
        def broken_parser(_):
            raise ValueError("synthetic failure")

        with self.assertRaises(AdapterError):
            MT103Adapter(broken_parser).parse("synthetic-message")

    def test_invalid_amount_is_rejected(self):
        def fake_parser(_):
            return {
                "transaction_id": "BAD-AMOUNT",
                "amount": "not-a-number",
                "currency": "USD",
            }

        with self.assertRaises(NormalizationError):
            PACS008Adapter(fake_parser).parse("synthetic-xml")


class TestAdapterPipelineIntegration(unittest.TestCase):
    def test_pacs008_adapter_pipeline_success(self):
        def fake_parser(_):
            return {
                "transaction_id": "PIPE-PACS-001",
                "amount": "500.00",
                "currency": "USD",
            }

        adapter = PACS008Adapter(fake_parser)
        result = ProcessingPipeline(adapter.parse).process("synthetic-xml")

        self.assertTrue(result.success)
        self.assertEqual(result.transaction.source_format, "PACS008")
        self.assertEqual(result.transaction.status, "VALIDATED")

    def test_mt103_adapter_pipeline_success(self):
        def fake_parser(_):
            return {
                "transaction_id": "PIPE-MT103-001",
                "amount": "750.25",
                "currency": "EUR",
            }

        adapter = MT103Adapter(fake_parser)
        result = ProcessingPipeline(adapter.parse).process("synthetic-message")

        self.assertTrue(result.success)
        self.assertEqual(result.transaction.source_format, "MT103")
        self.assertEqual(result.transaction.status, "VALIDATED")

    def test_invalid_transaction_rejected_by_pipeline(self):
        def fake_parser(_):
            return {
                "transaction_id": "PIPE-INVALID",
                "amount": "-100",
                "currency": "USD",
            }

        adapter = MT103Adapter(fake_parser)
        result = ProcessingPipeline(adapter.parse).process("synthetic-message")

        self.assertFalse(result.success)
        self.assertEqual(result.transaction.status, "REJECTED")
        self.assertTrue(result.errors)


if __name__ == "__main__":
    unittest.main()

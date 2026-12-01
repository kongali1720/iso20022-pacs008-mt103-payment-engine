import unittest
from decimal import Decimal

from payment_engine.models import CanonicalTransaction
from payment_engine.validation import validate_transaction
from payment_engine.core.pipeline import ProcessingPipeline


class TestCanonicalTransaction(unittest.TestCase):
    def test_serialization(self):
        tx = CanonicalTransaction(
            transaction_id="TEST-001",
            source_format="PACS008",
            amount=Decimal("1250.00"),
            currency="USD",
        )

        result = tx.to_dict()

        self.assertEqual(result["transaction_id"], "TEST-001")
        self.assertEqual(result["amount"], "1250.00")
        self.assertEqual(result["currency"], "USD")

    def test_json_serialization(self):
        tx = CanonicalTransaction(
            transaction_id="TEST-002",
            source_format="MT103",
            amount=Decimal("10.50"),
            currency="EUR",
        )

        json_output = tx.to_json()

        self.assertIn('"transaction_id": "TEST-002"', json_output)
        self.assertIn('"amount": "10.50"', json_output)


class TestPhase2Validation(unittest.TestCase):
    def test_valid_transaction(self):
        tx = CanonicalTransaction(
            transaction_id="TEST-VALID",
            source_format="MT103",
            amount=Decimal("100.00"),
            currency="USD",
        )

        self.assertEqual(validate_transaction(tx), [])

    def test_zero_amount_rejected(self):
        tx = CanonicalTransaction(
            transaction_id="TEST-ZERO",
            source_format="PACS008",
            amount=Decimal("0"),
            currency="USD",
        )

        errors = validate_transaction(tx)
        self.assertIn("amount must be greater than zero", errors)

    def test_invalid_currency_rejected(self):
        tx = CanonicalTransaction(
            transaction_id="TEST-CURRENCY",
            source_format="MT103",
            amount=Decimal("100"),
            currency="US",
        )

        errors = validate_transaction(tx)
        self.assertIn("currency must be a 3-letter uppercase code", errors)

    def test_missing_transaction_id_rejected(self):
        tx = CanonicalTransaction(
            transaction_id="",
            source_format="MT103",
        )

        errors = validate_transaction(tx)
        self.assertIn("transaction_id is required", errors)


class TestProcessingPipeline(unittest.TestCase):
    def test_successful_pipeline(self):
        def fake_parser(_):
            return CanonicalTransaction(
                transaction_id="PIPE-001",
                source_format="PACS008",
                amount=Decimal("250.00"),
                currency="USD",
            )

        result = ProcessingPipeline(fake_parser).process("synthetic-input")

        self.assertTrue(result.success)
        self.assertEqual(result.transaction.status, "VALIDATED")
        self.assertEqual(result.errors, [])

    def test_validation_failure_pipeline(self):
        def fake_parser(_):
            return CanonicalTransaction(
                transaction_id="PIPE-002",
                source_format="MT103",
                amount=Decimal("-10"),
                currency="USD",
            )

        result = ProcessingPipeline(fake_parser).process("synthetic-input")

        self.assertFalse(result.success)
        self.assertEqual(result.transaction.status, "REJECTED")
        self.assertTrue(result.errors)

    def test_parser_exception(self):
        def broken_parser(_):
            raise ValueError("synthetic parser failure")

        result = ProcessingPipeline(broken_parser).process("bad-input")

        self.assertFalse(result.success)
        self.assertIsNone(result.transaction)
        self.assertTrue(result.errors)


class TestSourceFormatContract(unittest.TestCase):

    def test_invalid_source_format_rejected(self):
        tx = CanonicalTransaction(
            transaction_id="FORMAT-INVALID-001",
            source_format="INVALID",
            amount=Decimal("100.00"),
            currency="USD",
        )

        errors = validate_transaction(tx)

        self.assertIn("source_format is unsupported", errors)

    def test_unknown_source_format_is_allowed(self):
        tx = CanonicalTransaction(
            transaction_id="FORMAT-UNKNOWN-001",
            source_format="UNKNOWN",
            amount=Decimal("100.00"),
            currency="USD",
        )

        errors = validate_transaction(tx)

        self.assertEqual(errors, [])


if __name__ == "__main__":
    unittest.main()

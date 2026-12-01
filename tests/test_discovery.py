import unittest

from payment_engine.adapters.discovery import (
    create_adapter,
    discover_parser,
)


class TestDiscoveryErrors(unittest.TestCase):

    def test_discover_parser_rejects_unsupported_format(self):
        with self.assertRaisesRegex(ValueError, "Unsupported source format"):
            discover_parser("INVALID")

    def test_create_adapter_rejects_unsupported_format(self):
        with self.assertRaisesRegex(ValueError, "Unsupported source format"):
            create_adapter("INVALID")


if __name__ == "__main__":
    unittest.main()

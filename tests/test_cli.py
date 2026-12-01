import json
import sys
import tempfile
import unittest
from pathlib import Path
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch, Mock

from payment_engine import cli


class TestCLI(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.input_file = Path(self.temp_dir.name) / "sample.xml"
        self.input_file.write_text("<SyntheticMessage/>", encoding="utf-8")

    def tearDown(self):
        self.temp_dir.cleanup()

    def run_cli(self, args):
        with patch.object(sys, "argv", ["payment-engine"] + args):
            return cli.main()

    def test_missing_required_arguments(self):
        with patch.object(sys, "argv", ["payment-engine"]):
            with self.assertRaises(SystemExit) as exc:
                cli.main()

        self.assertEqual(exc.exception.code, 2)

    def test_invalid_format(self):
        with patch.object(
            sys,
            "argv",
            [
                "payment-engine",
                "--format",
                "INVALID",
                "--input",
                str(self.input_file),
            ],
        ):
            with self.assertRaises(SystemExit) as exc:
                cli.main()

        self.assertEqual(exc.exception.code, 2)

    def test_missing_input_file(self):
        missing_file = Path(self.temp_dir.name) / "missing.xml"

        with patch.object(
            sys,
            "argv",
            [
                "payment-engine",
                "--format",
                "PACS008",
                "--input",
                str(missing_file),
            ],
        ):
            with self.assertRaises(SystemExit) as exc:
                cli.main()

        self.assertEqual(exc.exception.code, 2)

    @patch("payment_engine.cli.process_message")
    def test_successful_processing_outputs_json(self, mock_process):
        fake_result = Mock()
        fake_result.success = True
        fake_result.to_dict.return_value = {
            "success": True,
            "status": "VALID",
        }
        mock_process.return_value = fake_result

        output = StringIO()

        with patch.object(
            sys,
            "argv",
            [
                "payment-engine",
                "--format",
                "PACS008",
                "--input",
                str(self.input_file),
            ],
        ):
            with redirect_stdout(output):
                exit_code = cli.main()

        self.assertEqual(exit_code, 0)

        mock_process.assert_called_once_with(
            "PACS008",
            "<SyntheticMessage/>",
        )

        parsed_output = json.loads(output.getvalue())

        self.assertEqual(parsed_output["success"], True)
        self.assertEqual(parsed_output["status"], "VALID")

    @patch("payment_engine.cli.process_message")
    def test_processing_failure_returns_exit_code_2(self, mock_process):
        fake_result = Mock()
        fake_result.success = False
        fake_result.to_dict.return_value = {
            "success": False,
            "status": "FAILED",
        }
        mock_process.return_value = fake_result

        output = StringIO()

        with patch.object(
            sys,
            "argv",
            [
                "payment-engine",
                "--format",
                "MT103",
                "--input",
                str(self.input_file),
            ],
        ):
            with redirect_stdout(output):
                exit_code = cli.main()

        self.assertEqual(exit_code, 2)

        mock_process.assert_called_once_with(
            "MT103",
            "<SyntheticMessage/>",
        )

        parsed_output = json.loads(output.getvalue())

        self.assertFalse(parsed_output["success"])
        self.assertEqual(parsed_output["status"], "FAILED")


if __name__ == "__main__":
    unittest.main()

import contextlib
import io
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import run_required_vendor_tests as vendor_runner


class TestRequiredVendorUnitTests(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)

        self.root = Path(self.temp.name).resolve()

        self.test_directory = (
            self.root / "vendor-submissions"
        )

        self.test_directory.mkdir()

        self.shared_directory = (
            self.root / "test-homes"
        )

        self.shared_directory.mkdir()

        self.shared_runner = (
            self.shared_directory
            / "run_required_unit_tests.py"
        )

        self.shared_runner.write_text(
            "# Fictional shared runner\n",
            encoding="utf-8",
        )

        self.required_suites = {
            "test_first.py": 2,
            "test_second.py": 3,
            "test_third.py": 4,
        }

        for filename in self.required_suites:
            (
                self.test_directory / filename
            ).write_text(
                "# Fictional test file\n",
                encoding="utf-8",
            )

    def validate_inventory(
        self,
        required_suites=None,
        expected_suite_count=3,
        expected_total_tests=9,
        test_directory=None,
    ):
        if required_suites is None:
            required_suites = self.required_suites

        if test_directory is None:
            test_directory = self.test_directory

        return vendor_runner.validate_test_inventory(
            test_directory,
            required_suites,
            expected_suite_count,
            expected_total_tests,
        )

    def execute_wrapper(self):
        output = io.StringIO()

        with patch.multiple(
            vendor_runner,
            REQUIRED_TEST_SUITES=self.required_suites,
            REQUIRED_SUITE_COUNT=3,
            REQUIRED_TOTAL_TESTS=9,
        ):
            with contextlib.redirect_stdout(output):
                result = (
                    vendor_runner.run_required_vendor_tests(
                        self.test_directory,
                        self.shared_runner,
                    )
                )

        return result, output.getvalue()

    # Inventory validation: 12 tests

    def test_valid_inventory_accepted(self):
        self.assertEqual(
            self.validate_inventory(),
            [],
        )

    def test_missing_directory_rejected(self):
        errors = self.validate_inventory(
            test_directory=self.root / "missing",
        )

        self.assertIn(
            "Vendor test directory does not exist",
            errors,
        )

    def test_symbolic_link_directory_rejected(self):
        link = self.root / "linked-directory"

        link.symlink_to(
            self.test_directory,
            target_is_directory=True,
        )

        errors = self.validate_inventory(
            test_directory=link,
        )

        self.assertIn(
            "Vendor test directory cannot be "
            "a symbolic link",
            errors,
        )

    def test_missing_required_file_rejected(self):
        (
            self.test_directory / "test_first.py"
        ).unlink()

        self.assertIn(
            "Missing required test file: test_first.py",
            self.validate_inventory(),
        )

    def test_unregistered_test_file_rejected(self):
        (
            self.test_directory / "test_extra.py"
        ).write_text(
            "# Unregistered test\n",
            encoding="utf-8",
        )

        self.assertIn(
            "Unregistered test file: test_extra.py",
            self.validate_inventory(),
        )

    def test_non_test_file_allowed(self):
        (
            self.test_directory / "README.md"
        ).write_text(
            "Fictional documentation",
            encoding="utf-8",
        )

        self.assertEqual(
            self.validate_inventory(),
            [],
        )

    def test_symbolic_link_test_file_rejected(self):
        path = (
            self.test_directory / "test_first.py"
        )

        path.unlink()

        target = self.root / "target.py"

        target.write_text(
            "# Fictional target\n",
            encoding="utf-8",
        )

        path.symlink_to(target)

        self.assertIn(
            "Test file cannot be a symbolic link: "
            "test_first.py",
            self.validate_inventory(),
        )

    def test_directory_named_as_test_file_rejected(self):
        path = (
            self.test_directory / "test_first.py"
        )

        path.unlink()
        path.mkdir()

        self.assertIn(
            "Invalid required test file: test_first.py",
            self.validate_inventory(),
        )

    def test_incorrect_suite_count_rejected(self):
        self.assertIn(
            "Unexpected required test suite count",
            self.validate_inventory(
                expected_suite_count=4,
            ),
        )

    def test_incorrect_total_count_rejected(self):
        self.assertIn(
            "Unexpected required total test count",
            self.validate_inventory(
                expected_total_tests=10,
            ),
        )

    def test_zero_and_negative_counts_rejected(self):
        for invalid_count in (0, -1):
            with self.subTest(count=invalid_count):
                suites = dict(self.required_suites)

                suites["test_first.py"] = (
                    invalid_count
                )

                self.assertIn(
                    "Required test counts must be "
                    "positive integers",
                    self.validate_inventory(
                        required_suites=suites,
                    ),
                )

    def test_non_integer_counts_rejected(self):
        for invalid_count in ("2", 2.0, True):
            with self.subTest(count=invalid_count):
                suites = dict(self.required_suites)

                suites["test_first.py"] = (
                    invalid_count
                )

                self.assertIn(
                    "Required test counts must be "
                    "positive integers",
                    self.validate_inventory(
                        required_suites=suites,
                    ),
                )

    # Shared runner verification: 3 tests

    def test_missing_shared_runner_rejected(self):
        self.shared_runner.unlink()

        with patch.object(
            vendor_runner,
            "execute_required_suite",
        ) as execute:
            result, output = self.execute_wrapper()

        self.assertEqual(result, 1)

        self.assertIn(
            "Shared unit test enforcement "
            "script is missing or invalid",
            output,
        )

        execute.assert_not_called()

    def test_symbolic_link_shared_runner_rejected(self):
        self.shared_runner.unlink()

        target = self.root / "shared-target.py"

        target.write_text(
            "# Fictional target\n",
            encoding="utf-8",
        )

        self.shared_runner.symlink_to(target)

        with patch.object(
            vendor_runner,
            "execute_required_suite",
        ) as execute:
            result, output = self.execute_wrapper()

        self.assertEqual(result, 1)

        self.assertIn(
            "Shared unit test enforcement "
            "script is missing or invalid",
            output,
        )

        execute.assert_not_called()

    def test_directory_as_shared_runner_rejected(self):
        self.shared_runner.unlink()
        self.shared_runner.mkdir()

        with patch.object(
            vendor_runner,
            "execute_required_suite",
        ) as execute:
            result, output = self.execute_wrapper()

        self.assertEqual(result, 1)

        self.assertIn(
            "Shared unit test enforcement "
            "script is missing or invalid",
            output,
        )

        execute.assert_not_called()

    # Execution safeguards: 6 tests

    def test_inventory_failure_prevents_execution(self):
        (
            self.test_directory / "test_first.py"
        ).unlink()

        with patch.object(
            vendor_runner,
            "execute_required_suite",
        ) as execute:
            result, output = self.execute_wrapper()

        self.assertEqual(result, 1)

        self.assertIn(
            "Missing required test file",
            output,
        )

        execute.assert_not_called()

    def test_failed_suite_rejected(self):
        with patch.object(
            vendor_runner,
            "execute_required_suite",
            return_value=1,
        ) as execute:
            result, output = self.execute_wrapper()

        self.assertEqual(result, 1)

        self.assertIn(
            "Required vendor test suite failed",
            output,
        )

        self.assertEqual(execute.call_count, 1)

    def test_later_suite_failure_stops_execution(self):
        with patch.object(
            vendor_runner,
            "execute_required_suite",
            side_effect=[0, 1, 0],
        ) as execute:
            result, output = self.execute_wrapper()

        self.assertEqual(result, 1)
        self.assertEqual(execute.call_count, 2)

        self.assertIn(
            "test_second.py",
            output,
        )

        self.assertNotIn(
            "ALL REQUIRED VENDOR UNIT TESTS PASSED",
            output,
        )

    def test_execution_timeout_rejected(self):
        with patch.object(
            vendor_runner,
            "execute_required_suite",
            side_effect=subprocess.TimeoutExpired(
                cmd="fictional-command",
                timeout=120,
            ),
        ):
            result, output = self.execute_wrapper()

        self.assertEqual(result, 1)

        self.assertIn(
            "Required test suite execution failed",
            output,
        )

    def test_execution_os_error_rejected(self):
        with patch.object(
            vendor_runner,
            "execute_required_suite",
            side_effect=OSError(
                "Fictional execution error"
            ),
        ):
            result, output = self.execute_wrapper()

        self.assertEqual(result, 1)

        self.assertIn(
            "Required test suite execution failed",
            output,
        )

    def test_subprocess_configuration(self):
        with patch.object(
            vendor_runner.subprocess,
            "run",
            return_value=subprocess.CompletedProcess(
                args=[],
                returncode=0,
            ),
        ) as execute:
            result = (
                vendor_runner.execute_required_suite(
                    "test_first.py",
                    2,
                    self.test_directory,
                    self.shared_runner,
                )
            )

        self.assertEqual(result, 0)

        args, kwargs = execute.call_args

        self.assertEqual(
            args[0][0],
            sys.executable,
        )

        self.assertEqual(args[0][1], "-c")

        self.assertIn(
            "run_required_unit_tests",
            args[0][2],
        )

        self.assertIn(
            "test_first.py",
            args[0][2],
        )

        self.assertEqual(
            kwargs["cwd"],
            self.test_directory,
        )

        self.assertEqual(kwargs["timeout"], 120)
        self.assertFalse(kwargs["check"])

    # Reporting and acceptance: 4 tests

    def test_all_required_suites_accepted(self):
        with patch.object(
            vendor_runner,
            "execute_required_suite",
            return_value=0,
        ) as execute:
            result, output = self.execute_wrapper()

        self.assertEqual(result, 0)
        self.assertEqual(execute.call_count, 3)

        self.assertIn(
            "ALL REQUIRED VENDOR UNIT TESTS PASSED",
            output,
        )

    def test_each_suite_receives_correct_count(self):
        with patch.object(
            vendor_runner,
            "execute_required_suite",
            return_value=0,
        ) as execute:
            result, output = self.execute_wrapper()

        self.assertEqual(result, 0)

        actual_calls = [
            call.args
            for call in execute.call_args_list
        ]

        expected_calls = [
            (
                filename,
                count,
                self.test_directory,
                self.shared_runner,
            )
            for filename, count
            in self.required_suites.items()
        ]

        self.assertEqual(
            actual_calls,
            expected_calls,
        )

    def test_verified_counts_reported(self):
        with patch.object(
            vendor_runner,
            "execute_required_suite",
            return_value=0,
        ):
            result, output = self.execute_wrapper()

        self.assertEqual(result, 0)

        self.assertIn(
            "Required test suites: 3",
            output,
        )

        self.assertIn(
            "Required unit tests: 9",
            output,
        )

        self.assertIn(
            "Verified test suites: 3/3",
            output,
        )

        self.assertIn(
            "Verified unit tests: 9/9",
            output,
        )

    def test_failure_does_not_report_success(self):
        with patch.object(
            vendor_runner,
            "execute_required_suite",
            return_value=1,
        ):
            result, output = self.execute_wrapper()

        self.assertEqual(result, 1)

        self.assertNotIn(
            "ALL REQUIRED VENDOR UNIT TESTS PASSED",
            output,
        )

        self.assertNotIn(
            "Verified unit tests:",
            output,
        )


if __name__ == "__main__":
    unittest.main()

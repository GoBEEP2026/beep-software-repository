import subprocess
import sys
from pathlib import Path


REPOSITORY_ROOT = Path(
    __file__
).resolve().parent.parent

VENDOR_TEST_DIRECTORY = (
    REPOSITORY_ROOT / "vendor-submissions"
)

SHARED_RUNNER = (
    REPOSITORY_ROOT
    / "test-homes"
    / "run_required_unit_tests.py"
)


REQUIRED_TEST_SUITES = {
    "test_governance_fixture.py": 26,
    "test_production_governance.py": 35,
    "test_validate_submission.py": 40,
    "test_run_required_vendor_tests.py": 25,
}

REQUIRED_SUITE_COUNT = 4
REQUIRED_TOTAL_TESTS = 126


def validate_test_inventory(
    test_directory,
    required_suites,
    expected_suite_count,
    expected_total_tests,
):
    """
    Validate the required vendor test inventory.

    Reject missing or unregistered test files,
    symbolic links, and inconsistent test counts.
    """

    test_directory = Path(test_directory)

    errors = []

    if not test_directory.is_dir():
        return [
            "Vendor test directory does not exist"
        ]

    if test_directory.is_symlink():
        return [
            "Vendor test directory cannot be "
            "a symbolic link"
        ]

    if len(required_suites) != expected_suite_count:
        errors.append(
            "Unexpected required test suite count"
        )

    if any(
        type(count) is not int or count <= 0
        for count in required_suites.values()
    ):
        errors.append(
            "Required test counts must be "
            "positive integers"
        )

    elif (
        sum(required_suites.values())
        != expected_total_tests
    ):
        errors.append(
            "Unexpected required total test count"
        )

    required_files = set(required_suites)

    discovered_files = {
        path.name
        for path in test_directory.glob(
            "test_*.py"
        )
    }

    for filename in sorted(
        required_files - discovered_files
    ):
        errors.append(
            f"Missing required test file: "
            f"{filename}"
        )

    for filename in sorted(
        discovered_files - required_files
    ):
        errors.append(
            f"Unregistered test file: "
            f"{filename}"
        )

    for filename in sorted(
        required_files & discovered_files
    ):
        path = test_directory / filename

        if path.is_symlink():
            errors.append(
                f"Test file cannot be a "
                f"symbolic link: {filename}"
            )

        elif not path.is_file():
            errors.append(
                f"Invalid required test file: "
                f"{filename}"
            )

    return errors


def execute_required_suite(
    test_filename,
    expected_count,
    test_directory,
    shared_runner,
):
    """
    Execute one required suite in an isolated
    Python process using the shared runner.
    """

    shared_runner = Path(shared_runner)
    test_directory = Path(test_directory)

    command = (
        "import sys\n"
        f"sys.path.insert(0, "
        f"{str(shared_runner.parent.resolve())!r})\n"
        "from run_required_unit_tests import "
        "run_required_unit_tests\n"
        "sys.exit(run_required_unit_tests("
        f"{test_filename!r}, "
        f"{expected_count!r}, "
        f"{str(test_directory.resolve())!r}))\n"
    )

    result = subprocess.run(
        [sys.executable, "-c", command],
        cwd=test_directory,
        check=False,
        timeout=120,
    )

    return result.returncode


def run_required_vendor_tests(
    test_directory=VENDOR_TEST_DIRECTORY,
    shared_runner=SHARED_RUNNER,
):
    """
    Enforce all required vendor test suites
    and the combined unit test baseline.
    """

    test_directory = Path(test_directory)
    shared_runner = Path(shared_runner)

    errors = validate_test_inventory(
        test_directory,
        REQUIRED_TEST_SUITES,
        REQUIRED_SUITE_COUNT,
        REQUIRED_TOTAL_TESTS,
    )

    if (
        not shared_runner.is_file()
        or shared_runner.is_symlink()
    ):
        errors.append(
            "Shared unit test enforcement "
            "script is missing or invalid"
        )

    if errors:
        for error in errors:
            print(f"ERROR: {error}")

        return 1

    verified_suites = 0
    verified_tests = 0

    print(
        "REQUIRED VENDOR UNIT TEST VALIDATION",
        flush=True,
    )

    print(
        f"Required test suites: "
        f"{REQUIRED_SUITE_COUNT}",
        flush=True,
    )

    print(
        f"Required unit tests: "
        f"{REQUIRED_TOTAL_TESTS}",
        flush=True,
    )

    for filename, expected_count in (
        REQUIRED_TEST_SUITES.items()
    ):
        try:
            return_code = execute_required_suite(
                filename,
                expected_count,
                test_directory,
                shared_runner,
            )

        except (
            OSError,
            subprocess.TimeoutExpired,
        ) as exc:
            print(
                f"ERROR: Required test suite "
                f"execution failed: {exc}"
            )

            return 1

        if return_code != 0:
            print(
                f"ERROR: Required vendor test "
                f"suite failed: {filename}"
            )

            return 1

        verified_suites += 1
        verified_tests += expected_count

    if verified_suites != REQUIRED_SUITE_COUNT:
        print(
            "ERROR: Unexpected verified "
            "test suite count"
        )

        return 1

    if verified_tests != REQUIRED_TOTAL_TESTS:
        print(
            "ERROR: Unexpected verified "
            "unit test count"
        )

        return 1

    print(
        "ALL REQUIRED VENDOR UNIT TESTS PASSED"
    )

    print(
        f"Verified test suites: "
        f"{verified_suites}/"
        f"{REQUIRED_SUITE_COUNT}"
    )

    print(
        f"Verified unit tests: "
        f"{verified_tests}/"
        f"{REQUIRED_TOTAL_TESTS}"
    )

    return 0


if __name__ == "__main__":
    sys.exit(
        run_required_vendor_tests()
    )

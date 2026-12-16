"""
B.E.E.P. Software Consistency Repository

Controlled Python dependency hash enforcement demonstrations.

Baseline: BEEP-PYDEP-001
Status: DEVELOPMENT

These demonstrations verify package integrity enforcement.
They do not establish package safety or operational approval.

The authoritative dependency lock file is never intentionally
modified. All controlled test files and virtual environments
are created in temporary directories.
"""

import hashlib
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


REPOSITORY_ROOT = Path(__file__).resolve().parent.parent

LOCK_FILE = (
    REPOSITORY_ROOT
    / "vendor-submissions"
    / "requirements.lock.txt"
)

PACKAGE_NAME = "jsonschema"

PACKAGE_VERSION = "4.26.0"

WHEEL_FILENAME = (
    "jsonschema-4.26.0-py3-none-any.whl"
)

PACKAGE_INDEX = "https://pypi.org/simple"

REQUIRED_DEMONSTRATIONS = 6

COMMAND_TIMEOUT = 120


def calculate_sha256(path):
    """Calculate the SHA-256 digest of a file."""

    return hashlib.sha256(path.read_bytes()).hexdigest()


def require(condition, message):
    """Reject an unsuccessful demonstration."""

    if not condition:
        raise RuntimeError(message)


def clean_environment():
    """Remove inherited pip and Python configuration overrides."""

    environment = {
        key: value
        for key, value in os.environ.items()
        if not key.upper().startswith("PIP_")
        and key.upper() not in {
            "PYTHONPATH",
            "PYTHONHOME",
            "PYTHONUSERBASE",
        }
    }

    environment["PIP_CONFIG_FILE"] = os.devnull
    environment["PYTHONNOUSERSITE"] = "1"

    return environment


def execute_command(arguments, working_directory):
    """Execute a controlled subprocess and capture its output."""

    result = subprocess.run(
        [str(argument) for argument in arguments],
        cwd=str(working_directory),
        env=clean_environment(),
        capture_output=True,
        text=True,
        errors="replace",
        timeout=COMMAND_TIMEOUT,
        check=False,
    )

    output = result.stdout + "\n" + result.stderr

    return result.returncode, output


def read_authorized_hash(lock_contents):
    """Extract the authorized jsonschema distribution hash."""

    normalized = re.sub(
        r"\\[ \t]*\r?\n",
        " ",
        lock_contents,
    )

    pattern = (
        rf"^[ \t]*{re.escape(PACKAGE_NAME)}"
        rf"=={re.escape(PACKAGE_VERSION)}"
        r"[ \t]+--hash=sha256:"
        r"([a-f0-9]{64})[ \t]*$"
    )

    matches = re.findall(
        pattern,
        normalized,
        flags=re.MULTILINE,
    )

    require(
        len(matches) == 1,
        "Expected exactly one authorized package hash",
    )

    return matches[0]


def create_virtual_environment(directory):
    """Create a fresh isolated Python environment."""

    require(
        not directory.exists(),
        "Test virtual environment already exists",
    )

    returncode, output = execute_command(
        [
            sys.executable,
            "-m",
            "venv",
            directory,
        ],
        directory.parent,
    )

    require(
        returncode == 0,
        f"Virtual environment creation failed:\n{output}",
    )

    if os.name == "nt":
        python_path = directory / "Scripts" / "python.exe"
    else:
        python_path = directory / "bin" / "python"

    require(
        python_path.is_file(),
        "Virtual environment Python was not created",
    )

    return python_path


def write_requirements(path, requirement):
    """Write a temporary controlled requirements file."""

    path.write_text(
        requirement + "\n",
        encoding="utf-8",
    )

    return path


def download_verified_wheel(
    python_path,
    requirements_path,
    wheel_directory,
    authorized_hash,
    working_directory,
):
    """Download the authorized wheel and verify its digest."""

    wheel_directory.mkdir()

    returncode, output = execute_command(
        [
            python_path,
            "-m",
            "pip",
            "--isolated",
            "--disable-pip-version-check",
            "download",
            "--require-hashes",
            "--only-binary=:all:",
            "--no-cache-dir",
            "--no-deps",
            "--index-url",
            PACKAGE_INDEX,
            "--dest",
            wheel_directory,
            "-r",
            requirements_path,
        ],
        working_directory,
    )

    require(
        returncode == 0,
        f"Authorized wheel download failed:\n{output}",
    )

    wheel_path = wheel_directory / WHEEL_FILENAME

    require(
        wheel_path.is_file(),
        "Expected authorized wheel was not downloaded",
    )

    require(
        len(list(wheel_directory.iterdir())) == 1,
        "Unexpected distribution files were downloaded",
    )

    require(
        calculate_sha256(wheel_path) == authorized_hash,
        "Downloaded wheel does not match authorized SHA-256",
    )

    return wheel_path


def offline_install(
    python_path,
    requirements_path,
    wheel_directory,
    working_directory,
):
    """Run pip hash enforcement without network access."""

    return execute_command(
        [
            python_path,
            "-m",
            "pip",
            "--isolated",
            "--disable-pip-version-check",
            "install",
            "--require-hashes",
            "--only-binary=:all:",
            "--no-cache-dir",
            "--no-index",
            "--no-deps",
            "--find-links",
            wheel_directory,
            "-r",
            requirements_path,
        ],
        working_directory,
    )


def verify_package_absent(
    python_path,
    working_directory,
):
    """Verify that the test package is not installed."""

    code = (
        "from importlib.metadata import "
        "version, PackageNotFoundError\n"
        "try:\n"
        "    version('jsonschema')\n"
        "except PackageNotFoundError:\n"
        "    print('PACKAGE ABSENT')\n"
        "else:\n"
        "    raise SystemExit('PACKAGE ALREADY INSTALLED')\n"
    )

    returncode, output = execute_command(
        [python_path, "-c", code],
        working_directory,
    )

    require(
        returncode == 0
        and "PACKAGE ABSENT" in output,
        f"Package absence verification failed:\n{output}",
    )


def verify_installed_version(
    python_path,
    working_directory,
):
    """Verify the exact installed package version."""

    code = (
        "from importlib.metadata import version\n"
        f"print(version({PACKAGE_NAME!r}))\n"
    )

    returncode, output = execute_command(
        [python_path, "-c", code],
        working_directory,
    )

    require(
        returncode == 0
        and output.strip() == PACKAGE_VERSION,
        f"Installed version verification failed:\n{output}",
    )


def require_rejection(
    returncode,
    output,
    expected_messages,
):
    """Require rejection for the intended security reason."""

    require(
        returncode != 0,
        "Unauthorized package installation was accepted",
    )

    normalized_output = output.lower()

    require(
        all(
            message.lower() in normalized_output
            for message in expected_messages
        ),
        (
            "Installation failed for an unexpected reason:\n"
            f"{output}"
        ),
    )


def run_demonstrations(work_directory, authorized_hash):
    """Execute five controlled package installation tests."""

    completed = 0

    valid_requirement = (
        f"{PACKAGE_NAME}=={PACKAGE_VERSION} "
        f"--hash=sha256:{authorized_hash}"
    )

    valid_lock = write_requirements(
        work_directory / "valid-requirements.txt",
        valid_requirement,
    )

    download_python = create_virtual_environment(
        work_directory / "download-venv"
    )

    wheel_directory = work_directory / "verified-wheels"

    verified_wheel = download_verified_wheel(
        download_python,
        valid_lock,
        wheel_directory,
        authorized_hash,
        work_directory,
    )

    print("Authorized wheel retrieved and verified.")
    print(f"Wheel: {verified_wheel.name}")
    print(f"SHA-256: {authorized_hash}")
    print("Subsequent package tests use offline installation.")
    print()

    # PHD-001: Correct SHA-256 hash must be accepted.

    valid_python = create_virtual_environment(
        work_directory / "valid-hash-venv"
    )

    verify_package_absent(
        valid_python,
        work_directory,
    )

    returncode, output = offline_install(
        valid_python,
        valid_lock,
        wheel_directory,
        work_directory,
    )

    require(
        returncode == 0,
        f"Valid package hash was rejected:\n{output}",
    )

    verify_installed_version(
        valid_python,
        work_directory,
    )

    print("PASS PHD-001: Correct SHA-256 hash accepted")
    completed += 1

    # PHD-002: Incorrect SHA-256 hash must be rejected.

    replacement = "0" if authorized_hash[0] != "0" else "1"

    incorrect_hash = replacement + authorized_hash[1:]

    incorrect_lock = write_requirements(
        work_directory / "incorrect-hash.txt",
        (
            f"{PACKAGE_NAME}=={PACKAGE_VERSION} "
            f"--hash=sha256:{incorrect_hash}"
        ),
    )

    incorrect_python = create_virtual_environment(
        work_directory / "incorrect-hash-venv"
    )

    verify_package_absent(
        incorrect_python,
        work_directory,
    )

    returncode, output = offline_install(
        incorrect_python,
        incorrect_lock,
        wheel_directory,
        work_directory,
    )

    require_rejection(
        returncode,
        output,
        [
            "do not match the hashes",
            incorrect_hash,
            authorized_hash,
        ],
    )

    verify_package_absent(
        incorrect_python,
        work_directory,
    )

    print("PASS PHD-002: Incorrect SHA-256 hash rejected")
    completed += 1

    # PHD-003: Missing SHA-256 hash must be rejected.

    missing_hash_lock = write_requirements(
        work_directory / "missing-hash.txt",
        f"{PACKAGE_NAME}=={PACKAGE_VERSION}",
    )

    missing_hash_python = create_virtual_environment(
        work_directory / "missing-hash-venv"
    )

    verify_package_absent(
        missing_hash_python,
        work_directory,
    )

    returncode, output = offline_install(
        missing_hash_python,
        missing_hash_lock,
        wheel_directory,
        work_directory,
    )

    require_rejection(
        returncode,
        output,
        [
            "hashes are required",
            authorized_hash,
        ],
    )

    verify_package_absent(
        missing_hash_python,
        work_directory,
    )

    print("PASS PHD-003: Missing SHA-256 hash rejected")
    completed += 1

    # PHD-004: Unpinned package version must be rejected.

    unpinned_lock = write_requirements(
        work_directory / "unpinned-version.txt",
        (
            f"{PACKAGE_NAME}>=4.18 "
            f"--hash=sha256:{authorized_hash}"
        ),
    )

    unpinned_python = create_virtual_environment(
        work_directory / "unpinned-version-venv"
    )

    verify_package_absent(
        unpinned_python,
        work_directory,
    )

    returncode, output = offline_install(
        unpinned_python,
        unpinned_lock,
        wheel_directory,
        work_directory,
    )

    require_rejection(
        returncode,
        output,
        [
            "require-hashes",
            "pinned",
            "==",
        ],
    )

    verify_package_absent(
        unpinned_python,
        work_directory,
    )

    print("PASS PHD-004: Unpinned package version rejected")
    completed += 1

    # PHD-005: Modified package distribution must be rejected.

    modified_directory = work_directory / "modified-wheels"

    modified_directory.mkdir()

    modified_wheel = modified_directory / WHEEL_FILENAME

    shutil.copyfile(
        verified_wheel,
        modified_wheel,
    )

    with modified_wheel.open("ab") as handle:
        handle.write(
            b"\nBEEP CONTROLLED INTEGRITY TEST\n"
        )

    modified_hash = calculate_sha256(modified_wheel)

    require(
        modified_hash != authorized_hash,
        "Controlled wheel modification did not change its hash",
    )

    modified_python = create_virtual_environment(
        work_directory / "modified-wheel-venv"
    )

    verify_package_absent(
        modified_python,
        work_directory,
    )

    returncode, output = offline_install(
        modified_python,
        valid_lock,
        modified_directory,
        work_directory,
    )

    require_rejection(
        returncode,
        output,
        [
            "do not match the hashes",
            authorized_hash,
            modified_hash,
        ],
    )

    verify_package_absent(
        modified_python,
        work_directory,
    )

    require(
        calculate_sha256(verified_wheel) == authorized_hash,
        "Original verified wheel was unexpectedly modified",
    )

    print("PASS PHD-005: Modified package distribution rejected")
    completed += 1

    return completed


def main():
    """Execute all required dependency security demonstrations."""

    print("=" * 60)
    print("B.E.E.P. DEPENDENCY HASH ENFORCEMENT")
    print("Baseline: BEEP-PYDEP-001")
    print("Status: DEVELOPMENT")
    print("=" * 60)

    try:
        require(
            LOCK_FILE.is_file()
            and not LOCK_FILE.is_symlink(),
            "Authoritative dependency lock file is invalid",
        )

        original_contents = LOCK_FILE.read_bytes()

        original_hash = hashlib.sha256(
            original_contents
        ).hexdigest()

        authorized_hash = read_authorized_hash(
            original_contents.decode("utf-8")
        )

        completed = 0

        try:
            with tempfile.TemporaryDirectory(
                prefix="beep-dependency-demonstrations-"
            ) as temporary_directory:

                completed = run_demonstrations(
                    Path(temporary_directory),
                    authorized_hash,
                )

        finally:
            # PHD-006: Authoritative lock file preservation.

            require(
                LOCK_FILE.is_file()
                and not LOCK_FILE.is_symlink(),
                "Authoritative lock file is missing or invalid",
            )

            require(
                LOCK_FILE.read_bytes() == original_contents,
                "Authoritative lock file contents changed",
            )

            require(
                calculate_sha256(LOCK_FILE) == original_hash,
                "Authoritative lock file SHA-256 changed",
            )

            print(
                "PASS PHD-006: "
                "Authoritative lock file preserved"
            )

            completed += 1

        require(
            completed == REQUIRED_DEMONSTRATIONS,
            "Required demonstration count mismatch",
        )

        print()
        print("=" * 60)
        print(
            "ALL CONTROLLED DEPENDENCY HASH "
            "ENFORCEMENT DEMONSTRATIONS PASSED"
        )
        print(
            f"Verified demonstrations: "
            f"{completed}/{REQUIRED_DEMONSTRATIONS}"
        )
        print("Authoritative lock file unchanged.")
        print("Temporary test files removed.")
        print("Operational approval is not implied.")
        print("=" * 60)

        return 0

    except Exception as error:
        print()
        print("DEPENDENCY HASH ENFORCEMENT DEMONSTRATION FAILED")
        print(f"ERROR: {error}")

        return 1


if __name__ == "__main__":
    sys.exit(main())


import hashlib
import json
import sys

from datetime import datetime, timezone
from pathlib import Path

import pandas as pd


# ============================================================
# PROJECT CONFIGURATION
# ============================================================

ROOT_DIR = Path(__file__).resolve().parent.parent

FROZEN_DIR = ROOT_DIR / "data" / "versions" / "v2"

MANIFEST_PATH = FROZEN_DIR / "dataset_manifest.json"

RESULTS_DIR = ROOT_DIR / "results"

REPORT_PATH = (
    RESULTS_DIR / "frozen_dataset_integrity_report.json"
)

EXPECTED_VERSION = "2.0"

EXPECTED_RESEARCH_TASKS = 50
EXPECTED_PILOT_TASKS = 5
EXPECTED_FILE_COUNT = 18

EXPECTED_DATASET_HASHES = {
    "research_tasks.csv":
        "851d859b34624e938ee2c12f438fb00fb7f69433eb14eb9f6019a0fa2994012f",

    "pilot_tasks.csv":
        "ad4deede18585ba986672a01e54f21f9917adc3662a8469afb54ff373e7a4a30",
}


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def calculate_hash(file_path):

    return hashlib.sha256(
        file_path.read_bytes()
    ).hexdigest()


def load_manifest():

    if not MANIFEST_PATH.is_file():

        raise FileNotFoundError(
            f"Dataset manifest not found: {MANIFEST_PATH}"
        )

    return json.loads(
        MANIFEST_PATH.read_text(
            encoding="utf-8-sig"
        )
    )


def record_check(results, name, passed, details=""):

    results.append({
        "check": name,
        "passed": bool(passed),
        "details": details,
    })

    status = "PASS" if passed else "FAIL"

    print(f"[{status}] {name}")

    if details:

        print(f"       {details}")


# ============================================================
# MANIFEST VALIDATION
# ============================================================

def verify_manifest(manifest, results):

    print("\nVERIFYING DATASET MANIFEST")
    print("-" * 60)

    record_check(
        results,
        "Dataset version",
        manifest.get("dataset_version") == EXPECTED_VERSION,
        f"Version: {manifest.get('dataset_version')}",
    )

    record_check(
        results,
        "Dataset freeze status",
        manifest.get("status") == "DATASET_CONTENT_FROZEN",
        f"Status: {manifest.get('status')}",
    )

    files = manifest.get("files", {})

    record_check(
        results,
        "Manifest file count",
        len(files) == EXPECTED_FILE_COUNT,
        f"Expected: {EXPECTED_FILE_COUNT}, "
        f"Actual: {len(files)}",
    )

    validation = manifest.get("validation", {})

    record_check(
        results,
        "Recorded structural validation",
        validation.get("structural_validation") == "PASSED",
    )

    record_check(
        results,
        "Recorded content validation",
        validation.get("content_validation") == "PASSED",
    )

    for filename, expected_hash in (
        EXPECTED_DATASET_HASHES.items()
    ):

        recorded_hash = files.get(
            filename, {}
        ).get("sha256")

        record_check(
            results,
            f"Original frozen fingerprint: {filename}",
            recorded_hash == expected_hash,
        )


# ============================================================
# FILE INTEGRITY VALIDATION
# ============================================================

def verify_files(manifest, results):

    print("\nVERIFYING FROZEN FILES")
    print("-" * 60)

    manifest_files = manifest.get("files", {})

    frozen_root = FROZEN_DIR.resolve()

    for relative_path, metadata in manifest_files.items():

        file_path = (
            FROZEN_DIR / relative_path
        ).resolve()

        if not file_path.is_relative_to(frozen_root):

            record_check(
                results,
                f"File path: {relative_path}",
                False,
                "Invalid path outside frozen directory.",
            )

            continue

        if not file_path.is_file():

            record_check(
                results,
                relative_path,
                False,
                "Frozen file is missing.",
            )

            continue

        actual_hash = calculate_hash(file_path)

        expected_hash = metadata.get("sha256")

        actual_size = file_path.stat().st_size

        expected_size = metadata.get("size_bytes")

        hash_matches = actual_hash == expected_hash

        size_matches = actual_size == expected_size

        record_check(
            results,
            relative_path,
            hash_matches and size_matches,
            f"SHA256 match: {hash_matches}; "
            f"File size match: {size_matches}",
        )

    actual_files = {
        path.relative_to(FROZEN_DIR).as_posix()
        for path in FROZEN_DIR.rglob("*")
        if path.is_file()
        and path != MANIFEST_PATH
    }

    expected_files = set(manifest_files.keys())

    unexpected_files = actual_files - expected_files

    missing_files = expected_files - actual_files

    record_check(
        results,
        "Frozen file inventory",
        actual_files == expected_files,
        f"Unexpected files: {sorted(unexpected_files)}; "
        f"Missing files: {sorted(missing_files)}",
    )


# ============================================================
# DATASET RECORD VALIDATION
# ============================================================

def verify_dataset_records(results):

    print("\nVERIFYING DATASET RECORDS")
    print("-" * 60)

    research = pd.read_csv(
        FROZEN_DIR / "research_tasks.csv",
        dtype=str,
        keep_default_na=False,
    )

    pilot = pd.read_csv(
        FROZEN_DIR / "pilot_tasks.csv",
        dtype=str,
        keep_default_na=False,
    )

    record_check(
        results,
        "Research task count",
        len(research) == EXPECTED_RESEARCH_TASKS,
        f"Actual: {len(research)}",
    )

    record_check(
        results,
        "Pilot task count",
        len(pilot) == EXPECTED_PILOT_TASKS,
        f"Actual: {len(pilot)}",
    )

    record_check(
        results,
        "Unique research task IDs",
        research["task_id"].is_unique,
    )

    record_check(
        results,
        "Unique pilot task IDs",
        pilot["task_id"].is_unique,
    )

    overlap = set(
        research["task_id"]
    ).intersection(
        set(pilot["task_id"])
    )

    record_check(
        results,
        "Research and pilot dataset separation",
        len(overlap) == 0,
        f"Overlapping task IDs: {sorted(overlap)}",
    )


# ============================================================
# INTEGRITY REPORT
# ============================================================

def save_report(results):

    RESULTS_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    passed_checks = sum(
        item["passed"]
        for item in results
    )

    failed_checks = len(results) - passed_checks

    report = {
        "dataset_version": EXPECTED_VERSION,

        "verified_at_utc": datetime.now(
            timezone.utc
        ).isoformat(),

        "total_checks": len(results),

        "passed_checks": passed_checks,

        "failed_checks": failed_checks,

        "status": (
            "PASSED"
            if failed_checks == 0
            else "FAILED"
        ),

        "checks": results,
    }

    REPORT_PATH.write_text(
        json.dumps(report, indent=4),
        encoding="utf-8",
    )

    return report


# ============================================================
# REUSABLE VERIFICATION FUNCTION
# ============================================================

def verify_frozen_dataset():

    results = []

    print("=" * 60)
    print("AI RELIABILITY RESEARCH - INTEGRITY VERIFICATION")
    print("=" * 60)

    try:

        manifest = load_manifest()

        verify_manifest(manifest, results)

        verify_files(manifest, results)

        if all(item["passed"] for item in results):

            verify_dataset_records(results)

        else:

            print(
                "\nDataset record checks skipped "
                "because integrity verification failed."
            )

    except Exception as error:

        record_check(
            results,
            "Verification execution",
            False,
            str(error),
        )

    report = save_report(results)

    print("\n" + "=" * 60)
    print("FROZEN DATASET INTEGRITY SUMMARY")
    print("=" * 60)

    print(f"Dataset version: {EXPECTED_VERSION}")
    print(f"Total checks: {report['total_checks']}")
    print(f"Passed checks: {report['passed_checks']}")
    print(f"Failed checks: {report['failed_checks']}")
    print(f"Integrity status: {report['status']}")
    print(f"Report saved to: {REPORT_PATH}")

    print("=" * 60)

    return report


# ============================================================
# COMMAND LINE EXECUTION
# ============================================================

if __name__ == "__main__":

    report = verify_frozen_dataset()

    if report["status"] != "PASSED":

        sys.exit(1)

    sys.exit(0)

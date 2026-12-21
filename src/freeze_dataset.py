
import hashlib
import json
import shutil
import sys
import platform
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd


ROOT_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = ROOT_DIR / "data"
RESULTS_DIR = ROOT_DIR / "results"
PAPER_DIR = ROOT_DIR / "paper"
SRC_DIR = ROOT_DIR / "src"

FREEZE_DIR = DATA_DIR / "versions" / "v2"
TEMP_DIR = DATA_DIR / "versions" / "v2_staging"

DATASET_VERSION = "2.0"


REQUIRED_FILES = {
    "research_tasks.csv":
        DATA_DIR / "research_tasks.csv",

    "pilot_tasks.csv":
        DATA_DIR / "pilot_tasks.csv",

    "dataset_quality_review_final.csv":
        DATA_DIR / "dataset_quality_review_final.csv",

    "dataset_change_log.csv":
        DATA_DIR / "dataset_change_log.csv",

    "dataset_quality_summary.json":
        RESULTS_DIR / "dataset_quality_summary.json",

    "dataset_validation_report.json":
        RESULTS_DIR / "dataset_validation_report.json",

    "content_validation_report.json":
        RESULTS_DIR / "content_validation_report.json",

    "research_protocol.md":
        PAPER_DIR / "research_protocol.md",

    "generate_dataset.py":
        SRC_DIR / "generate_dataset.py",

    "validate_dataset.py":
        SRC_DIR / "validate_dataset.py",

    "validate_content.py":
        SRC_DIR / "validate_content.py",
}


def calculate_hash(file_path):

    return hashlib.sha256(
        file_path.read_bytes()
    ).hexdigest()


def load_json(file_path):

    return json.loads(
        file_path.read_text(
            encoding="utf-8-sig"
        )
    )


def verify_required_files():

    print("\nVERIFYING REQUIRED FILES")
    print("-" * 60)

    for filename, file_path in REQUIRED_FILES.items():

        if not file_path.is_file():

            raise FileNotFoundError(
                f"Required file missing: {file_path}"
            )

        print(f"[PASS] {filename}")

    if not (SRC_DIR / "task_bank").is_dir():

        raise FileNotFoundError(
            "Task bank directory is missing."
        )


def verify_validation_reports():

    print("\nVERIFYING VALIDATION REPORTS")
    print("-" * 60)

    reports = [
        RESULTS_DIR / "dataset_validation_report.json",
        RESULTS_DIR / "content_validation_report.json",
    ]

    for report_path in reports:

        report = load_json(report_path)

        status = str(
            report.get(
                "status",
                report.get("validation_status", "")
            )
        ).strip().upper()

        failed = report.get(
            "failed_checks",
            report.get("failed")
        )

        print(f"[INFO] Report: {report_path.name}")
        print(f"[INFO] Validation status: {status}")
        print(f"[INFO] Failed checks: {failed}")

        if status != "PASSED" or failed != 0:

            raise ValueError(
                f"Validation report did not pass: "
                f"{report_path.name}"
            )

        print(f"[PASS] {report_path.name}")

    content_report = load_json(
        RESULTS_DIR / "content_validation_report.json"
    )

    recorded_hashes = content_report.get(
        "dataset_hashes",
        {},
    )

    for filename in [
        "research_tasks.csv",
        "pilot_tasks.csv",
    ]:

        actual_hash = calculate_hash(
            DATA_DIR / filename
        )

        expected_hash = recorded_hashes.get(
            filename
        )

        if actual_hash != expected_hash:

            raise ValueError(
                f"Dataset fingerprint mismatch: {filename}. "
                "Run validation again before freezing."
            )

        print(
            f"[PASS] Current fingerprint: {filename}"
        )


def load_csv(file_path):

    return pd.read_csv(
        file_path,
        dtype=str,
        keep_default_na=False,
    )


def verify_dataset_records():

    print("\nVERIFYING DATASET RECORDS")
    print("-" * 60)

    research = load_csv(
        DATA_DIR / "research_tasks.csv"
    )

    pilot = load_csv(
        DATA_DIR / "pilot_tasks.csv"
    )

    quality_review = load_csv(
        DATA_DIR / "dataset_quality_review_final.csv"
    )

    change_log = load_csv(
        DATA_DIR / "dataset_change_log.csv"
    )

    if len(research) != 50:

        raise ValueError(
            "Expected 50 research tasks."
        )

    if len(pilot) != 5:

        raise ValueError(
            "Expected 5 pilot tasks."
        )

    if len(quality_review) != 55:

        raise ValueError(
            "Expected 55 quality review records."
        )

    if len(change_log) != 17:

        raise ValueError(
            "Expected 17 change log records."
        )

    combined = pd.concat(
        [research, pilot],
        ignore_index=True,
    )

    if not combined["task_id"].is_unique:

        raise ValueError(
            "Duplicate task IDs detected."
        )

    if not quality_review["task_id"].is_unique:

        raise ValueError(
            "Duplicate quality review task IDs."
        )

    if set(combined["task_id"]) != set(
        quality_review["task_id"]
    ):

        raise ValueError(
            "Quality review task IDs do not match."
        )

    fields = [
        "category",
        "difficulty",
        "task_description",
        "input_data",
        "answer_type",
        "risk_level",
    ]

    tasks = combined.set_index("task_id")
    review = quality_review.set_index("task_id")

    for task_id in tasks.index:

        for field in fields:

            actual = str(
                tasks.loc[task_id, field]
            ).replace("\r\n", "\n")

            reviewed = str(
                review.loc[task_id, field]
            ).replace("\r\n", "\n")

            if actual != reviewed:

                raise ValueError(
                    f"Quality review mismatch: "
                    f"{task_id}, {field}"
                )

    print("[PASS] 50 research tasks")
    print("[PASS] 5 pilot tasks")
    print("[PASS] 55 quality review records")
    print("[PASS] 17 change log records")
    print("[PASS] Unique task identifiers")
    print("[PASS] Quality review matches dataset")

    return {
        "research_tasks": len(research),
        "pilot_tasks": len(pilot),
        "total_tasks": len(combined),
        "quality_review_records": len(quality_review),
        "change_log_records": len(change_log),
    }


def copy_snapshot():

    print("\nCREATING DATASET SNAPSHOT")
    print("-" * 60)

    TEMP_DIR.mkdir(
        parents=True,
        exist_ok=False,
    )

    for filename, source in REQUIRED_FILES.items():

        destination = TEMP_DIR / filename

        shutil.copy2(
            source,
            destination,
        )

        if calculate_hash(source) != calculate_hash(
            destination
        ):

            raise ValueError(
                f"Snapshot copy mismatch: {filename}"
            )

        print(f"[COPIED] {filename}")

    shutil.copytree(
        SRC_DIR / "task_bank",
        TEMP_DIR / "task_bank",
        ignore=shutil.ignore_patterns(
            "__pycache__",
            "*.pyc",
        ),
    )

    print("[COPIED] task_bank")


def create_manifest(record_counts):

    print("\nGENERATING REPRODUCIBILITY MANIFEST")
    print("-" * 60)

    files = {}

    for file_path in sorted(
        TEMP_DIR.rglob("*")
    ):

        if file_path.is_file():

            relative_path = file_path.relative_to(
                TEMP_DIR
            ).as_posix()

            files[relative_path] = {
                "sha256": calculate_hash(file_path),
                "size_bytes": file_path.stat().st_size,
            }

    manifest = {
        "project": "AI Reliability Research",

        "dataset_version": DATASET_VERSION,

        "frozen_at_utc": datetime.now(
            timezone.utc
        ).isoformat(),

        "status": "DATASET_CONTENT_FROZEN",

        "record_counts": record_counts,

        "environment": {
            "python_version": platform.python_version(),
            "pandas_version": pd.__version__,
            "operating_system": platform.platform(),
        },

        "validation": {
            "structural_validation": "PASSED",
            "content_validation": "PASSED",
        },

        "remaining_verification": [
            "Reference answer verification",
            "Evaluation rubric verification",
            "Experimental fairness during pilot",
            "Scoring reliability",
        ],

        "methodological_limitations": [
            "AI-assisted synthetic dataset development",
            "Provisional difficulty classifications",
            "Conceptual overlap between some pilot and research tasks",
            "Researcher familiarity with dataset structure",
        ],

        "files": files,
    }

    manifest_path = (
        TEMP_DIR / "dataset_manifest.json"
    )

    manifest_path.write_text(
        json.dumps(manifest, indent=4),
        encoding="utf-8",
    )

    print("[CREATED] dataset_manifest.json")

    return manifest


def main():

    print("=" * 60)
    print("AI RELIABILITY RESEARCH - DATASET FREEZING")
    print("=" * 60)

    if FREEZE_DIR.exists() and any(
        FREEZE_DIR.iterdir()
    ):

        raise FileExistsError(
            "Frozen dataset already exists. "
            "Overwriting is not permitted."
        )

    if TEMP_DIR.exists():

        raise FileExistsError(
            "A staging directory already exists. "
            "Inspect it before retrying."
        )

    verify_required_files()

    verify_validation_reports()

    record_counts = verify_dataset_records()

    try:

        copy_snapshot()

        manifest = create_manifest(
            record_counts
        )

        if FREEZE_DIR.exists():

            FREEZE_DIR.rmdir()

        TEMP_DIR.rename(FREEZE_DIR)

    except Exception:

        if TEMP_DIR.exists():

            shutil.rmtree(TEMP_DIR)

        raise

    print("\n" + "=" * 60)
    print("DATASET FREEZING SUMMARY")
    print("=" * 60)

    print(f"Dataset version: {DATASET_VERSION}")
    print(f"Research tasks: {record_counts['research_tasks']}")
    print(f"Pilot tasks: {record_counts['pilot_tasks']}")
    print(f"Total tasks: {record_counts['total_tasks']}")
    print(f"Files fingerprinted: {len(manifest['files'])}")
    print("Status: DATASET CONTENT FROZEN")
    print(f"Snapshot saved to: {FREEZE_DIR}")
    print("=" * 60)


if __name__ == "__main__":

    try:

        main()

    except Exception as error:

        print(f"\n[ERROR] {error}")

        sys.exit(1)

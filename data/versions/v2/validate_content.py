
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd


ROOT_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = ROOT_DIR / "data"
BACKUP_DIR = DATA_DIR / "versions" / "v1"
RESULTS_DIR = ROOT_DIR / "results"
PROTOCOL_PATH = ROOT_DIR / "paper" / "research_protocol.md"


ORIGINAL_HASHES = {
    "research_tasks.csv":
        "772329aa8cf9db585ccb56fe092fefdd180e4b82d51534e063676d8da46789f2",

    "pilot_tasks.csv":
        "0c4a9a05b222b56592a153a7f7f839d2512ffb70cc3624412ffa537a0e4a6973",
}


# Fields that were intentionally revised.
EXPECTED_CHANGES = {
    "BC005": {"task_description"},
    "BC007": {"task_description"},
    "DC003": {"input_data"},
    "DC007": {"input_data"},
    "DC008": {"task_description"},
    "DC009": {"input_data"},
    "DS006": {"task_description"},
    "DS009": {"task_description"},
    "DI004": {"task_description", "input_data"},
    "DI006": {"task_description"},
    "BD008": {"task_description"},
    "BD009": {"task_description"},
    "PT004": {"task_description"},
}


# Required wording for the revised tasks.
CONTENT_RULES = {
    "BC005": {
        "task_description": [
            "actual expenditure minus budget",
            "monetary variance divided by budget",
            "two decimal places",
        ]
    },

    "BC007": {
        "task_description": [
            "full numerical precision",
            "intermediate calculations",
            "round only the final reported results",
        ]
    },

    "DC003": {
        "input_data": [
            "entire finance department",
            "unable to work",
        ]
    },

    "DC007": {
        "input_data": [
            "non-public employee handbook",
            "routine operational procedures only",
        ]
    },

    "DC008": {
        "task_description": [
            "first matching rule",
            "selected rule only",
            "do not evaluate lower priority rules",
        ]
    },

    "DC009": {
        "input_data": [
            "designated as restricted data",
            "suspected phishing email",
            "no confirmed unauthorized access",
        ]
    },

    "DS006": {
        "task_description": [
            "operating profit as revenue minus operating expenses",
            "reported factors contributing",
            "management forecasts",
        ]
    },

    "DS009": {
        "task_description": [
            "reported but unverified claims",
            "differing stakeholder experiences",
            "direct contradictions",
            "do not infer causal relationships",
        ]
    },

    "DI004": {
        "task_description": [
            "using only the policy provided in this task",
            "employees with no policy violations",
            "do not apply policies from other organizations",
        ],

        "input_data": [
            "meridian business services",
        ]
    },

    "DI006": {
        "task_description": [
            "each distinct issue once",
            "multiple-invoice policy violations",
            "separate issue types",
        ]
    },

    "BD008": {
        "task_description": [
            "expected acceptable outputs",
            "total monthly cost divided by expected acceptable outputs",
            "mandatory quality requirements",
            "full precision",
        ]
    },

    "BD009": {
        "task_description": [
            "percentage of manual completion time",
            "percentage of total weekly working hours",
            "percentage points",
            "realizable labor cost savings",
        ]
    },

    "PT004": {
        "task_description": [
            "each distinct issue once",
            "total number of occurrences",
            "correct calculated expense total",
            "identical repeated records",
        ]
    },
}


PROTOCOL_RULES = [
    "## Task Difficulty Calibration",
    "## Pilot Experiment Controls",
    "## Human Baseline Controls",
    "PT001",
    "PT005",
]


validation_results = []


def normalize_text(value):
    return " ".join(str(value).lower().split())


def calculate_hash(file_path):
    return hashlib.sha256(file_path.read_bytes()).hexdigest()


def record_check(name, passed, details):
    status = "PASS" if passed else "FAIL"

    validation_results.append({
        "check": name,
        "passed": bool(passed),
        "details": details,
    })

    print(f"[{status}] {name}")
    print(f"       {details}")


def load_dataset(file_path):

    dataset = pd.read_csv(
        file_path,
        dtype=str,
        keep_default_na=False,
    )

    dataset = dataset.set_index("task_id")

    if not dataset.index.is_unique:

        duplicate_ids = (
            dataset.index[
                dataset.index.duplicated()
            ]
            .unique()
            .tolist()
        )

        raise ValueError(
            f"Duplicate task IDs detected in "
            f"{file_path.name}: {duplicate_ids}"
        )

    return dataset


def validate_backup_integrity():
    print("\nVALIDATING ORIGINAL BACKUPS")
    print("-" * 60)

    for filename, expected_hash in ORIGINAL_HASHES.items():

        file_path = BACKUP_DIR / filename

        if not file_path.exists():
            record_check(
                f"{filename}: Backup integrity",
                False,
                "Backup file does not exist.",
            )
            continue

        actual_hash = calculate_hash(file_path)

        record_check(
            f"{filename}: Backup integrity",
            actual_hash == expected_hash,
            f"SHA256: {actual_hash}",
        )


def validate_dataset_changes(filename):
    print(f"\nCOMPARING DATASET VERSIONS: {filename}")
    print("-" * 60)

    original = load_dataset(BACKUP_DIR / filename)
    current = load_dataset(DATA_DIR / filename)

    same_ids = set(original.index) == set(current.index)
    same_columns = set(original.columns) == set(current.columns)

    record_check(
        f"{filename}: Task IDs preserved",
        same_ids,
        f"Original: {len(original)}, Current: {len(current)}",
    )

    record_check(
        f"{filename}: Columns preserved",
        same_columns,
        "Comparing original and current field names.",
    )

    if not same_ids or not same_columns:
        return current

    for task_id in original.index:

        changed_fields = {
            column
            for column in original.columns
            if original.loc[task_id, column]
            != current.loc[task_id, column]
        }

        expected_fields = EXPECTED_CHANGES.get(
            task_id,
            set(),
        )

        record_check(
            f"{task_id}: Expected field changes",
            changed_fields == expected_fields,
            f"Expected: {sorted(expected_fields)}; "
            f"Actual: {sorted(changed_fields)}",
        )

    return current


def validate_content_rules(dataset):
    print("\nVALIDATING REQUIRED CONTENT CORRECTIONS")
    print("-" * 60)

    for task_id, field_rules in CONTENT_RULES.items():

        if task_id not in dataset.index:
            record_check(
                f"{task_id}: Required task exists",
                False,
                "Task not found.",
            )
            continue

        for field, phrases in field_rules.items():

            if field not in dataset.columns:
                record_check(
                    f"{task_id}: Required field {field}",
                    False,
                    "Field not found.",
                )
                continue

            content = normalize_text(
                dataset.loc[task_id, field]
            )

            missing_phrases = [
                phrase
                for phrase in phrases
                if normalize_text(phrase) not in content
            ]

            record_check(
                f"{task_id}: {field} content",
                not missing_phrases,
                f"Missing required phrases: {missing_phrases}",
            )


def validate_research_protocol():
    print("\nVALIDATING RESEARCH PROTOCOL")
    print("-" * 60)

    if not PROTOCOL_PATH.exists():
        record_check(
            "Research protocol exists",
            False,
            "Research protocol file not found.",
        )
        return

    protocol = PROTOCOL_PATH.read_text(
        encoding="utf-8-sig"
    )

    normalized_protocol = normalize_text(protocol)

    for phrase in PROTOCOL_RULES:

        record_check(
            f"Protocol: {phrase}",
            normalize_text(phrase) in normalized_protocol,
            "Checking required protocol text.",
        )


def save_report():
    RESULTS_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    total = len(validation_results)

    passed = sum(
        result["passed"]
        for result in validation_results
    )

    failed = total - passed

    report = {
        "validated_at": datetime.now(
            timezone.utc
        ).isoformat(),

        "total_checks": total,
        "passed_checks": passed,
        "failed_checks": failed,

        "status": "PASSED" if failed == 0 else "FAILED",

        "dataset_hashes": {
            filename: calculate_hash(DATA_DIR / filename)
            for filename in ORIGINAL_HASHES
            if (DATA_DIR / filename).exists()
        },

        "checks": validation_results,
    }

    report_path = (
        RESULTS_DIR / "content_validation_report.json"
    )

    report_path.write_text(
        json.dumps(report, indent=4),
        encoding="utf-8",
    )

    print("\n" + "=" * 60)
    print("CONTENT VALIDATION SUMMARY")
    print("=" * 60)
    print(f"Total checks: {total}")
    print(f"Passed checks: {passed}")
    print(f"Failed checks: {failed}")
    print(f"Validation status: {report['status']}")
    print(f"Report saved to: {report_path}")
    print("=" * 60)

    return failed == 0


def main():
    print("=" * 60)
    print("AI RELIABILITY RESEARCH - CONTENT VALIDATION")
    print("=" * 60)

    try:
        validate_backup_integrity()

        research = validate_dataset_changes(
            "research_tasks.csv"
        )

        pilot = validate_dataset_changes(
            "pilot_tasks.csv"
        )

        combined = pd.concat(
            [research, pilot],
            verify_integrity=True,
        )

        validate_content_rules(combined)
        validate_research_protocol()

    except Exception as error:
        record_check(
            "Content validation execution",
            False,
            str(error),
        )

    success = save_report()

    if not success:
        raise SystemExit(1)


if __name__ == "__main__":
    main()

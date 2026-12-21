
import hashlib
import json
import pandas as pd

from datetime import datetime, timezone
from pathlib import Path

from config import (
    DATA_DIR,
    TASK_CATEGORIES,
    DIFFICULTY_LEVELS,
    TOTAL_TASKS
)


# ==========================================
# VALIDATION CONFIGURATION
# ==========================================

ROOT_DIR = Path(__file__).resolve().parent.parent

REPORT_DIR = ROOT_DIR / "results"

REQUIRED_COLUMNS = [
    "task_id",
    "category",
    "difficulty",
    "task_description",
    "input_data",
    "answer_type",
    "risk_level"
]

EXPECTED_DIFFICULTY = {
    "easy": 3,
    "medium": 4,
    "hard": 3
}

VALID_RISK_LEVELS = [
    "low",
    "medium",
    "high"
]

VALID_ANSWER_TYPES = [
    "numerical",
    "classification",
    "textual"
]

validation_results = []


# ==========================================
# VALIDATION REPORTING
# ==========================================

def record_check(name, passed, details=""):

    result = {
        "check": name,
        "passed": bool(passed),
        "details": str(details)
    }

    validation_results.append(result)

    status = "PASS" if passed else "FAIL"

    print(f"[{status}] {name}")

    if details:
        print(f"       {details}")


# ==========================================
# FILE FINGERPRINT
# ==========================================

def calculate_file_hash(file_path):

    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:

        for block in iter(
            lambda: file.read(65536),
            b""
        ):
            sha256.update(block)

    return sha256.hexdigest()


# ==========================================
# LOAD DATASETS
# ==========================================

def load_dataset(file_name):

    file_path = DATA_DIR / file_name

    if not file_path.exists():

        raise FileNotFoundError(
            f"Dataset not found: {file_path}"
        )

    dataframe = pd.read_csv(
        file_path,
        dtype=str,
        keep_default_na=False
    )

    print(
        f"[LOADED] {file_name}: "
        f"{len(dataframe)} records"
    )

    return dataframe, file_path


# ==========================================
# COMMON VALIDATION CHECKS
# ==========================================

def validate_common(dataframe, dataset_name):

    missing_columns = [
        column
        for column in REQUIRED_COLUMNS
        if column not in dataframe.columns
    ]

    record_check(
        f"{dataset_name}: Required columns",
        not missing_columns,
        f"Missing columns: {missing_columns}"
    )

    if missing_columns:
        return False

    duplicate_ids = dataframe.loc[
        dataframe["task_id"].duplicated(keep=False),
        "task_id"
    ].unique().tolist()

    record_check(
        f"{dataset_name}: Unique task IDs",
        not duplicate_ids,
        f"Duplicate IDs: {duplicate_ids}"
    )

    missing_values = {}

    for column in REQUIRED_COLUMNS:

        missing_count = (
            dataframe[column]
            .str.strip()
            .eq("")
            .sum()
        )

        if missing_count > 0:
            missing_values[column] = int(
                missing_count
            )

    record_check(
        f"{dataset_name}: No missing values",
        not missing_values,
        f"Missing values: {missing_values}"
    )

    invalid_categories = (
        set(dataframe["category"])
        - set(TASK_CATEGORIES)
    )

    record_check(
        f"{dataset_name}: Valid categories",
        not invalid_categories,
        f"Invalid categories: "
        f"{sorted(invalid_categories)}"
    )

    invalid_difficulties = (
        set(dataframe["difficulty"])
        - set(DIFFICULTY_LEVELS)
    )

    record_check(
        f"{dataset_name}: Valid difficulty levels",
        not invalid_difficulties,
        f"Invalid difficulties: "
        f"{sorted(invalid_difficulties)}"
    )

    invalid_risks = (
        set(dataframe["risk_level"])
        - set(VALID_RISK_LEVELS)
    )

    record_check(
        f"{dataset_name}: Valid risk levels",
        not invalid_risks,
        f"Invalid risk levels: "
        f"{sorted(invalid_risks)}"
    )

    invalid_answer_types = (
        set(dataframe["answer_type"])
        - set(VALID_ANSWER_TYPES)
    )

    record_check(
        f"{dataset_name}: Valid answer types",
        not invalid_answer_types,
        f"Invalid answer types: "
        f"{sorted(invalid_answer_types)}"
    )

    normalized_questions = (
        dataframe["task_description"]
        .str.lower()
        .str.replace(r"\s+", " ", regex=True)
        .str.strip()
        + " || " +
        dataframe["input_data"]
        .str.lower()
        .str.replace(r"\s+", " ", regex=True)
        .str.strip()
    )

    duplicate_questions = dataframe.loc[
        normalized_questions.duplicated(keep=False),
        "task_id"
    ].tolist()

    record_check(
        f"{dataset_name}: No duplicate questions",
        not duplicate_questions,
        f"Duplicate questions: {duplicate_questions}"
    )

    return True


# ==========================================
# MAIN DATASET VALIDATION
# ==========================================

def validate_research_dataset(dataframe):

    record_check(
        "Research dataset: Total task count",
        len(dataframe) == TOTAL_TASKS,
        f"Expected: {TOTAL_TASKS}, "
        f"Actual: {len(dataframe)}"
    )

    if not validate_common(
        dataframe,
        "Research dataset"
    ):
        return False

    for category in TASK_CATEGORIES:

        category_tasks = dataframe[
            dataframe["category"] == category
        ]

        record_check(
            f"{category}: Task count",
            len(category_tasks) == 10,
            f"Expected: 10, "
            f"Actual: {len(category_tasks)}"
        )

        actual_distribution = (
            category_tasks["difficulty"]
            .value_counts()
            .to_dict()
        )

        record_check(
            f"{category}: Difficulty distribution",
            actual_distribution == EXPECTED_DIFFICULTY,
            f"Actual: {actual_distribution}"
        )

    return True


# ==========================================
# PILOT DATASET VALIDATION
# ==========================================

def validate_pilot_dataset(dataframe):

    record_check(
        "Pilot dataset: Total task count",
        len(dataframe) == 5,
        f"Expected: 5, Actual: {len(dataframe)}"
    )

    if not validate_common(
        dataframe,
        "Pilot dataset"
    ):
        return False

    for category in TASK_CATEGORIES:

        category_count = len(
            dataframe[
                dataframe["category"] == category
            ]
        )

        record_check(
            f"Pilot coverage: {category}",
            category_count == 1,
            f"Expected: 1, Actual: {category_count}"
        )

    return True


# ==========================================
# CROSS-DATASET VALIDATION
# ==========================================

def validate_dataset_separation(
    research_df,
    pilot_df
):

    overlapping_ids = (
        set(research_df["task_id"])
        & set(pilot_df["task_id"])
    )

    record_check(
        "Research and pilot task ID separation",
        not overlapping_ids,
        f"Overlapping IDs: "
        f"{sorted(overlapping_ids)}"
    )

    def normalize_questions(dataframe):

        return (
            dataframe["task_description"]
            .str.lower()
            .str.replace(r"\s+", " ", regex=True)
            .str.strip()
            + " || " +
            dataframe["input_data"]
            .str.lower()
            .str.replace(r"\s+", " ", regex=True)
            .str.strip()
        )

    research_questions = set(
        normalize_questions(research_df)
    )

    pilot_questions = set(
        normalize_questions(pilot_df)
    )

    overlapping_questions = (
        research_questions & pilot_questions
    )

    record_check(
        "Research and pilot question separation",
        not overlapping_questions,
        f"Overlapping questions: "
        f"{len(overlapping_questions)}"
    )


# ==========================================
# SAVE VALIDATION REPORT
# ==========================================

def save_validation_report(
    research_df,
    pilot_df,
    research_path,
    pilot_path
):

    REPORT_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    passed_checks = sum(
        result["passed"]
        for result in validation_results
    )

    total_checks = len(validation_results)

    failed_checks = total_checks - passed_checks

    report = {
        "validation_timestamp": datetime.now(
            timezone.utc
        ).isoformat(),

        "research_task_count": len(research_df),

        "pilot_task_count": len(pilot_df),

        "total_checks": total_checks,

        "passed_checks": passed_checks,

        "failed_checks": failed_checks,

        "validation_status": (
            "PASSED"
            if failed_checks == 0
            else "FAILED"
        ),

        "dataset_hashes": {
            "research_tasks.csv":
                calculate_file_hash(research_path),

            "pilot_tasks.csv":
                calculate_file_hash(pilot_path)
        },

        "checks": validation_results
    }

    report_path = (
        REPORT_DIR / "dataset_validation_report.json"
    )

    with open(
        report_path,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            report,
            file,
            indent=4
        )

    print("\n" + "=" * 60)
    print("VALIDATION SUMMARY")
    print("=" * 60)

    print(f"Total checks: {total_checks}")
    print(f"Passed checks: {passed_checks}")
    print(f"Failed checks: {failed_checks}")

    print(
        f"Validation status: "
        f"{report['validation_status']}"
    )

    print(
        f"Report saved to: {report_path}"
    )

    print("=" * 60)

    return failed_checks


# ==========================================
# MAIN EXECUTION
# ==========================================

if __name__ == "__main__":

    print("=" * 60)
    print("AI RELIABILITY RESEARCH - DATASET VALIDATION")
    print("=" * 60)

    research_df, research_path = load_dataset(
        "research_tasks.csv"
    )

    pilot_df, pilot_path = load_dataset(
        "pilot_tasks.csv"
    )

    print("\nVALIDATING MAIN RESEARCH DATASET")
    print("-" * 60)

    research_schema_valid = (
        validate_research_dataset(research_df)
    )

    print("\nVALIDATING PILOT DATASET")
    print("-" * 60)

    pilot_schema_valid = (
        validate_pilot_dataset(pilot_df)
    )

    if research_schema_valid and pilot_schema_valid:

        print("\nVALIDATING DATASET SEPARATION")
        print("-" * 60)

        validate_dataset_separation(
            research_df,
            pilot_df
        )

    failed_checks = save_validation_report(
        research_df,
        pilot_df,
        research_path,
        pilot_path
    )

    if failed_checks > 0:
        raise SystemExit(1)

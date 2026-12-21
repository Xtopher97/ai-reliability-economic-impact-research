
import pandas as pd
import random

from task_bank import (
    business_calculations,
    data_classification,
    document_summarization,
    data_inconsistency,
    business_decision_support,
    pilot_tasks as pilot_task_bank
)

from config import (
    DATA_DIR,
    RESEARCH_SEED,
    TASK_CATEGORIES,
    DIFFICULTY_LEVELS,
    TOTAL_TASKS
)

random.seed(RESEARCH_SEED)

research_tasks = []
pilot_tasks = []


def add_task(
    task_id,
    category,
    difficulty,
    task_description,
    input_data,
    answer_type,
    risk_level,
    pilot=False
):
    """Register a research or pilot task."""

    if category not in TASK_CATEGORIES:
        raise ValueError(f"Invalid category: {category}")

    if difficulty not in DIFFICULTY_LEVELS:
        raise ValueError(f"Invalid difficulty: {difficulty}")

    task = {
        "task_id": task_id,
        "category": category,
        "difficulty": difficulty,
        "task_description": task_description,
        "input_data": input_data,
        "answer_type": answer_type,
        "risk_level": risk_level
    }

    if pilot:
        pilot_tasks.append(task)
    else:
        research_tasks.append(task)


def validate_dataset():
    """Validate the research dataset."""

    df = pd.DataFrame(research_tasks)

    if df.empty:
        print("[WARNING] No research tasks added yet.")
        return False

    if len(df) != TOTAL_TASKS:
        raise ValueError(
            f"Expected {TOTAL_TASKS} tasks, "
            f"found {len(df)}"
        )

    if df["task_id"].duplicated().any():
        raise ValueError("Duplicate task IDs detected.")

    if df.isnull().any().any():
        raise ValueError("Missing dataset values detected.")

    expected_distribution = {
        "easy": 3,
        "medium": 4,
        "hard": 3
    }

    for category in TASK_CATEGORIES:

        category_tasks = df[
            df["category"] == category
        ]

        distribution = (
            category_tasks["difficulty"]
            .value_counts()
            .to_dict()
        )

        if distribution != expected_distribution:
            raise ValueError(
                f"Invalid difficulty distribution "
                f"for {category}: {distribution}"
            )

    print("[SUCCESS] Research dataset validated.")

    return True


def initialize_record_files():
    """Create empty research record templates."""

    templates = {
        "reference_answers.csv": [
            "task_id",
            "expected_answer",
            "evaluation_criteria",
            "verification_method",
            "verification_status"
        ],

        "evaluation_rubric.csv": [
            "task_id",
            "criterion",
            "max_score",
            "scoring_rule"
        ],

        "human_baseline.csv": [
            "task_id",
            "human_answer",
            "completion_time_seconds",
            "completed_at",
            "notes"
        ]
    }

    for filename, columns in templates.items():

        file_path = DATA_DIR / filename

        if (
            not file_path.exists()
            or file_path.stat().st_size == 0
        ):
            pd.DataFrame(
                columns=columns
            ).to_csv(file_path, index=False)

            print(f"[CREATED] {filename}")

        else:
            print(f"[PRESERVED] {filename}")


def save_dataset():
    """Save validated research and pilot tasks."""

    if not validate_dataset():
        return

    pilot_df = pd.DataFrame(pilot_tasks)

    if len(pilot_df) != 5:
        raise ValueError("Expected exactly 5 pilot tasks.")

    if pilot_df["task_id"].duplicated().any():
        raise ValueError("Duplicate pilot task IDs.")

    if set(pilot_df["category"]) != set(TASK_CATEGORIES):
        raise ValueError("Pilot category coverage invalid.")

    research_df = pd.DataFrame(research_tasks)

    if set(research_df["task_id"]) & set(pilot_df["task_id"]):
        raise ValueError("Research and pilot IDs overlap.")

    research_df.to_csv(
        DATA_DIR / "research_tasks.csv",
        index=False
    )

    pilot_df.to_csv(
        DATA_DIR / "pilot_tasks.csv",
        index=False
    )

    print("[SUCCESS] Research tasks saved.")
    print("[SUCCESS] Pilot tasks saved.")





if __name__ == "__main__":

    print("=" * 60)
    print("AI RELIABILITY RESEARCH - DATASET GENERATOR")
    print("=" * 60)

    initialize_record_files()

    business_calculations.register_tasks(add_task)
    print("[REGISTERED] Business calculation tasks")

    data_classification.register_tasks(add_task)
    print("[REGISTERED] Data classification tasks")

    document_summarization.register_tasks(add_task)
    print("[REGISTERED] Document summarization tasks")

    data_inconsistency.register_tasks(add_task)
    print("[REGISTERED] Data inconsistency detection tasks")

    business_decision_support.register_tasks(add_task)
    print("[REGISTERED] Business decision support tasks")

    pilot_task_bank.register_tasks(add_task)
    print("[REGISTERED] Pilot tasks")

    print(f"Research tasks registered: {len(research_tasks)}")
    print(f"Pilot tasks registered: {len(pilot_tasks)}")

    if (
        len(research_tasks) == TOTAL_TASKS
        and len(pilot_tasks) == 5
    ):
        save_dataset()

        print("[SUCCESS] Dataset generation completed.")

    else:
        print(
            f"[IN PROGRESS] "
            f"{len(research_tasks)}/{TOTAL_TASKS} "
            f"research tasks registered."
        )

        print(
            f"[IN PROGRESS] "
            f"{len(pilot_tasks)}/5 pilot tasks registered."
        )

    print("=" * 60)

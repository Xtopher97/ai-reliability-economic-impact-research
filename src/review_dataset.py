
import pandas as pd

from datetime import datetime, timezone
from config import DATA_DIR


REVIEW_FILE = DATA_DIR / "dataset_quality_review.csv"

REVIEW_CRITERIA = [
    "clarity",
    "answerability",
    "verifiability",
    "difficulty_appropriate",
    "business_relevance",
    "economic_relevance",
    "task_independence",
    "model_fairness",
    "scoring_feasibility",
    "data_privacy"
]


def create_review_records():

    research_df = pd.read_csv(
        DATA_DIR / "research_tasks.csv",
        dtype=str,
        keep_default_na=False
    )

    pilot_df = pd.read_csv(
        DATA_DIR / "pilot_tasks.csv",
        dtype=str,
        keep_default_na=False
    )

    research_df["dataset_type"] = "research"
    pilot_df["dataset_type"] = "pilot"

    combined_df = pd.concat(
        [research_df, pilot_df],
        ignore_index=True
    )

    review_df = combined_df[
        [
            "task_id",
            "dataset_type",
            "category",
            "difficulty",
            "task_description",
            "input_data",
            "answer_type",
            "risk_level"
        ]
    ].copy()

    for criterion in REVIEW_CRITERIA:

        review_df[criterion] = "pending"

    review_df["review_status"] = "pending"
    review_df["reviewer"] = ""
    review_df["issues_identified"] = ""
    review_df["recommended_changes"] = ""
    review_df["review_notes"] = ""
    review_df["reviewed_at"] = ""

    review_df["created_at"] = datetime.now(
        timezone.utc
    ).isoformat()

    return review_df


def save_review_file(review_df):

    if REVIEW_FILE.exists():

        print(
            "[PRESERVED] "
            "dataset_quality_review.csv already exists."
        )

        print(
            "[INFO] Existing review records "
            "will not be overwritten."
        )

        return

    review_df.to_csv(
        REVIEW_FILE,
        index=False,
        encoding="utf-8-sig"
    )

    print(
        "[SUCCESS] Dataset quality review "
        "file created."
    )

    print(f"Location: {REVIEW_FILE}")


def display_summary(review_df):

    print("\n" + "=" * 60)
    print("DATASET QUALITY REVIEW SUMMARY")
    print("=" * 60)

    print(
        f"Total review records: "
        f"{len(review_df)}"
    )

    print(
        "Research task records: "
        f"{(review_df['dataset_type'] == 'research').sum()}"
    )

    print(
        "Pilot task records: "
        f"{(review_df['dataset_type'] == 'pilot').sum()}"
    )

    print(
        f"Review criteria per task: "
        f"{len(REVIEW_CRITERIA)}"
    )

    print(
        f"Total criterion assessments: "
        f"{len(review_df) * len(REVIEW_CRITERIA)}"
    )

    print("\nReview status distribution:")

    print(
        review_df["review_status"]
        .value_counts()
        .to_string()
    )

    print("=" * 60)


if __name__ == "__main__":

    print("=" * 60)
    print("AI RELIABILITY RESEARCH - QUALITY REVIEW")
    print("=" * 60)

    if REVIEW_FILE.exists():

        review_df = pd.read_csv(
            REVIEW_FILE,
            dtype=str,
            keep_default_na=False
        )

        print("[PRESERVED] Existing review file loaded.")

    else:

        review_df = create_review_records()

        save_review_file(review_df)

    display_summary(review_df)

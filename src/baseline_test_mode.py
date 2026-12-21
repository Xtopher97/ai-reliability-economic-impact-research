
import hashlib

from pathlib import Path

import pandas as pd

from .baseline_manager import BaselineManager


# ============================================================
# TEST MODE CONFIGURATION
# ============================================================

ROOT_DIR = Path(__file__).resolve().parent.parent

SANDBOX_DIR = ROOT_DIR / "tests" / "sandbox"

TEST_SESSION_PATH = (
    SANDBOX_DIR / "test_session.json"
)

TEST_BASELINE_PATH = (
    SANDBOX_DIR / "test_baseline.csv"
)

TEST_PARTICIPANT_ID = "TEST001"

TEST_DATASET_HASH = hashlib.sha256(
    b"AI Reliability Research Dummy Dataset v1"
).hexdigest()


# ============================================================
# DUMMY DATASET
# ============================================================

def create_test_dataset():

    records = []

    for number in range(1, 51):

        records.append({
            "task_id": f"TEST{number:03d}",

            "category": "interface_testing",

            "difficulty": "easy",

            "task_description": (
                f"Dummy interface test task {number}. "
                "Enter any sample answer to test "
                "the application functionality."
            ),

            "input_data": (
                "This is dummy testing information.\n"
                "It is not part of the research dataset.\n"
                f"Test record number: {number}"
            ),

            "answer_type": "textual",

            "risk_level": "low",
        })

    return pd.DataFrame(records).set_index(
        "task_id"
    )


# ============================================================
# TEST BASELINE MANAGER
# ============================================================

class TestModeBaselineManager(BaselineManager):

    def __init__(self):

        SANDBOX_DIR.mkdir(
            parents=True,
            exist_ok=True,
        )

        super().__init__(
            session_path=TEST_SESSION_PATH,
            baseline_path=TEST_BASELINE_PATH,
        )


    def load_dataset(self):

        self.tasks = create_test_dataset()

        self.dataset_hash = TEST_DATASET_HASH

        return self.tasks


    def initialize_session(self):

        session = super().initialize_session()

        session["participant_id"] = (
            TEST_PARTICIPANT_ID
        )

        session["environment"] = "TESTING"

        session["research_eligible"] = False

        self.save_session()

        return session


# ============================================================
# COMMAND LINE VERIFICATION
# ============================================================

if __name__ == "__main__":

    manager = TestModeBaselineManager()

    manager.load_dataset()

    print("=" * 60)
    print("BASELINE APPLICATION - TEST MODE")
    print("=" * 60)

    print("Environment: TESTING")

    print(f"Participant: {TEST_PARTICIPANT_ID}")

    print(f"Dummy tasks: {len(manager.tasks)}")

    print(f"Session path: {manager.session_path}")

    print(f"Baseline path: {manager.baseline_path}")

    print("Research eligible: False")

    print("Status: TEST MODE READY")

    print("=" * 60)

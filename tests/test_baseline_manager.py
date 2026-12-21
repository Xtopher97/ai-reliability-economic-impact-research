
import hashlib
import random
import sys
import tempfile
import unittest

from pathlib import Path
from unittest.mock import patch

import pandas as pd


# ============================================================
# PROJECT CONFIGURATION
# ============================================================

ROOT_DIR = Path(__file__).resolve().parent.parent

if str(ROOT_DIR) not in sys.path:

    sys.path.insert(0, str(ROOT_DIR))


from src.baseline_manager import (
    BaselineManager,
    RESEARCH_SEED,
    DATASET_VERSION,
    SESSION_PATH,
    BASELINE_PATH,
)


# ============================================================
# TEST HELPERS
# ============================================================

def file_fingerprint(path):

    if not path.exists():

        return None

    return hashlib.sha256(
        path.read_bytes()
    ).hexdigest()


def create_dummy_dataset():

    records = []

    for number in range(1, 51):

        records.append({
            "task_id": f"TEST{number:03d}",
            "category": "test_category",
            "difficulty": "easy",
            "task_description": (
                f"Dummy test instruction {number}"
            ),
            "input_data": "Synthetic testing input",
            "answer_type": "textual",
            "risk_level": "low",
        })

    return pd.DataFrame(records).set_index(
        "task_id"
    )


# ============================================================
# BASELINE MANAGER TEST SUITE
# ============================================================

class TestBaselineManager(unittest.TestCase):

    @classmethod
    def setUpClass(cls):

        cls.original_session_hash = (
            file_fingerprint(SESSION_PATH)
        )

        cls.original_baseline_hash = (
            file_fingerprint(BASELINE_PATH)
        )


    @classmethod
    def tearDownClass(cls):

        if file_fingerprint(SESSION_PATH) != (
            cls.original_session_hash
        ):

            raise AssertionError(
                "Actual research session was modified."
            )

        if file_fingerprint(BASELINE_PATH) != (
            cls.original_baseline_hash
        ):

            raise AssertionError(
                "Actual human baseline was modified."
            )

        print(
            "\nResearch record protection: PASSED"
        )


    def setUp(self):

        self.temp_directory = (
            tempfile.TemporaryDirectory()
        )

        self.addCleanup(
            self.temp_directory.cleanup
        )

        self.test_dir = Path(
            self.temp_directory.name
        )

        self.session_path = (
            self.test_dir / "test_session.json"
        )

        self.baseline_path = (
            self.test_dir / "test_baseline.csv"
        )

        self.manager = BaselineManager(
            session_path=self.session_path,
            baseline_path=self.baseline_path,
        )

        self.manager.tasks = create_dummy_dataset()

        self.manager.dataset_hash = (
            "TEST_DATASET_HASH"
        )

        self.manager.initialize_session()

        self.task_id = (
            self.manager.get_next_task_id()
        )


    def create_recovery_manager(self):

        manager = BaselineManager(
            session_path=self.session_path,
            baseline_path=self.baseline_path,
        )

        manager.tasks = create_dummy_dataset()

        manager.dataset_hash = (
            "TEST_DATASET_HASH"
        )

        manager.initialize_session()

        return manager


    # ========================================================
    # TEST 01 — SESSION INITIALIZATION
    # ========================================================

    def test_01_session_initialization(self):

        self.assertTrue(
            self.session_path.exists()
        )

        self.assertEqual(
            len(self.manager.session["tasks"]),
            50,
        )

        self.assertEqual(
            self.manager.session["dataset_version"],
            DATASET_VERSION,
        )


    # ========================================================
    # TEST 02 — RANDOMIZED TASK ORDER
    # ========================================================

    def test_02_randomized_task_order(self):

        expected_order = sorted(
            self.manager.tasks.index.tolist()
        )

        random.Random(
            RESEARCH_SEED
        ).shuffle(expected_order)

        self.assertEqual(
            self.manager.session["task_order"],
            expected_order,
        )


    # ========================================================
    # TEST 03 — INITIAL PROGRESS
    # ========================================================

    def test_03_initial_progress(self):

        progress = self.manager.get_progress()

        self.assertEqual(
            progress["completed_tasks"],
            0,
        )

        self.assertEqual(
            progress["remaining_tasks"],
            50,
        )

        self.assertEqual(
            progress["completion_percentage"],
            0,
        )


    # ========================================================
    # TEST 04 — TASK CONCEALMENT
    # ========================================================

    def test_04_task_concealment(self):

        with self.assertRaises(RuntimeError):

            self.manager.get_task(
                self.task_id
            )


    # ========================================================
    # TEST 05 — START TASK
    # ========================================================

    def test_05_start_task(self):

        task = self.manager.start_task(
            self.task_id
        )

        self.assertEqual(
            task["task_id"],
            self.task_id,
        )

        record = self.manager.get_task_record(
            self.task_id
        )

        self.assertEqual(
            record["status"],
            "in_progress",
        )

        self.assertIsNotNone(
            record["started_at"]
        )


    # ========================================================
    # TEST 06 — TASK ORDER ENFORCEMENT
    # ========================================================

    def test_06_task_order_enforcement(self):

        second_task = (
            self.manager.session["task_order"][1]
        )

        with self.assertRaises(ValueError):

            self.manager.start_task(
                second_task
            )


    # ========================================================
    # TEST 07 — TIMER ACCURACY
    # ========================================================

    def test_07_timer_accuracy(self):

        with patch(
            "src.baseline_manager.time.time",
            return_value=1000.0,
        ):

            self.manager.start_task(
                self.task_id
            )

        with patch(
            "src.baseline_manager.time.time",
            return_value=1060.0,
        ):

            elapsed = (
                self.manager.get_elapsed_seconds(
                    self.task_id
                )
            )

        self.assertAlmostEqual(
            elapsed,
            60.0,
            places=3,
        )


    # ========================================================
    # TEST 08 — DRAFT SAVING
    # ========================================================

    def test_08_draft_saving(self):

        self.manager.start_task(
            self.task_id
        )

        self.manager.save_draft(
            self.task_id,
            "Dummy draft answer",
            "Dummy research notes",
        )

        record = self.manager.get_task_record(
            self.task_id
        )

        self.assertEqual(
            record["answer"],
            "Dummy draft answer",
        )

        self.assertEqual(
            record["notes"],
            "Dummy research notes",
        )


    # ========================================================
    # TEST 09 — DRAFT RECOVERY
    # ========================================================

    def test_09_draft_recovery(self):

        self.manager.start_task(
            self.task_id
        )

        self.manager.save_draft(
            self.task_id,
            "Saved dummy answer",
            "Saved dummy notes",
        )

        recovered = (
            self.create_recovery_manager()
        )

        record = recovered.get_task_record(
            self.task_id
        )

        self.assertEqual(
            record["answer"],
            "Saved dummy answer",
        )

        self.assertEqual(
            record["notes"],
            "Saved dummy notes",
        )


    # ========================================================
    # TEST 10 — PAUSE TASK
    # ========================================================

    def test_10_pause_task(self):

        self.manager.start_task(
            self.task_id
        )

        self.manager.pause_task(
            self.task_id,
            "Dummy interruption",
        )

        record = self.manager.get_task_record(
            self.task_id
        )

        self.assertEqual(
            record["status"],
            "paused",
        )

        self.assertIsNone(
            record["running_since"]
        )

        self.assertEqual(
            len(record["interruptions"]),
            1,
        )


    # ========================================================
    # TEST 11 — PAUSED TIME EXCLUSION
    # ========================================================

    def test_11_paused_time_exclusion(self):

        with patch(
            "src.baseline_manager.time.time",
            return_value=1000.0,
        ):

            self.manager.start_task(
                self.task_id
            )

        with patch(
            "src.baseline_manager.time.time",
            return_value=1030.0,
        ):

            self.manager.pause_task(
                self.task_id,
                "Test break",
            )

        with patch(
            "src.baseline_manager.time.time",
            return_value=1090.0,
        ):

            elapsed = (
                self.manager.get_elapsed_seconds(
                    self.task_id
                )
            )

        self.assertAlmostEqual(
            elapsed,
            30.0,
            places=3,
        )


    # ========================================================
    # TEST 12 — RESUME TASK
    # ========================================================

    def test_12_resume_task(self):

        self.manager.start_task(
            self.task_id
        )

        self.manager.pause_task(
            self.task_id,
            "Test interruption",
        )

        self.manager.resume_task(
            self.task_id
        )

        record = self.manager.get_task_record(
            self.task_id
        )

        self.assertEqual(
            record["status"],
            "in_progress",
        )

        self.assertIsNotNone(
            record["interruptions"][0]["resumed_at"]
        )


    # ========================================================
    # TEST 13 — ACCUMULATED ACTIVE TIME
    # ========================================================

    def test_13_accumulated_active_time(self):

        with patch(
            "src.baseline_manager.time.time",
            return_value=1000.0,
        ):

            self.manager.start_task(
                self.task_id
            )

        with patch(
            "src.baseline_manager.time.time",
            return_value=1030.0,
        ):

            self.manager.pause_task(
                self.task_id,
                "Test break",
            )

        with patch(
            "src.baseline_manager.time.time",
            return_value=1090.0,
        ):

            self.manager.resume_task(
                self.task_id
            )

        with patch(
            "src.baseline_manager.time.time",
            return_value=1110.0,
        ):

            elapsed = (
                self.manager.get_elapsed_seconds(
                    self.task_id
                )
            )

        self.assertAlmostEqual(
            elapsed,
            50.0,
            places=3,
        )


    # ========================================================
    # TEST 14 — BLANK ANSWER REJECTION
    # ========================================================

    def test_14_blank_answer_rejection(self):

        self.manager.start_task(
            self.task_id
        )

        with self.assertRaises(ValueError):

            self.manager.submit_answer(
                self.task_id,
                "   ",
            )


    # ========================================================
    # TEST 15 — FINAL SUBMISSION
    # ========================================================

    def test_15_final_submission(self):

        self.manager.start_task(
            self.task_id
        )

        record = self.manager.submit_answer(
            self.task_id,
            "Dummy final answer",
            "Test notes",
        )

        self.assertEqual(
            record["status"],
            "completed",
        )

        self.assertIsNotNone(
            record["completed_at"]
        )

        self.assertIsNone(
            record["running_since"]
        )


    # ========================================================
    # TEST 16 — CSV EXPORT
    # ========================================================

    def test_16_csv_export(self):

        self.manager.start_task(
            self.task_id
        )

        self.manager.submit_answer(
            self.task_id,
            "Dummy exported answer",
        )

        self.assertTrue(
            self.baseline_path.exists()
        )

        exported = pd.read_csv(
            self.baseline_path,
            dtype=str,
            keep_default_na=False,
        )

        self.assertEqual(
            len(exported),
            1,
        )

        self.assertEqual(
            exported.iloc[0]["task_id"],
            self.task_id,
        )

        self.assertEqual(
            exported.iloc[0]["human_answer"],
            "Dummy exported answer",
        )

        self.assertEqual(
            len(exported.columns),
            15,
        )


    # ========================================================
    # TEST 17 — DUPLICATE SUBMISSION PREVENTION
    # ========================================================

    def test_17_duplicate_submission(self):

        self.manager.start_task(
            self.task_id
        )

        self.manager.submit_answer(
            self.task_id,
            "Original dummy answer",
        )

        with self.assertRaises(ValueError):

            self.manager.submit_answer(
                self.task_id,
                "Modified dummy answer",
            )


    # ========================================================
    # TEST 18 — COMPLETED ANSWER PROTECTION
    # ========================================================

    def test_18_completed_answer_protection(self):

        self.manager.start_task(
            self.task_id
        )

        self.manager.submit_answer(
            self.task_id,
            "Completed dummy answer",
        )

        with self.assertRaises(ValueError):

            self.manager.save_draft(
                self.task_id,
                "Attempted modification",
            )


    # ========================================================
    # TEST 19 — PROGRESS UPDATE
    # ========================================================

    def test_19_progress_update(self):

        self.manager.start_task(
            self.task_id
        )

        self.manager.submit_answer(
            self.task_id,
            "Dummy completed answer",
        )

        progress = self.manager.get_progress()

        self.assertEqual(
            progress["completed_tasks"],
            1,
        )

        self.assertEqual(
            progress["remaining_tasks"],
            49,
        )

        self.assertEqual(
            progress["completion_percentage"],
            2.0,
        )


    # ========================================================
    # TEST 20 — NEXT TASK ADVANCEMENT
    # ========================================================

    def test_20_next_task_advancement(self):

        expected_next = (
            self.manager.session["task_order"][1]
        )

        self.manager.start_task(
            self.task_id
        )

        self.manager.submit_answer(
            self.task_id,
            "Dummy answer",
        )

        self.assertEqual(
            self.manager.get_next_task_id(),
            expected_next,
        )


    # ========================================================
    # TEST 21 — COMPLETED SESSION RECOVERY
    # ========================================================

    def test_21_completed_session_recovery(self):

        self.manager.start_task(
            self.task_id
        )

        self.manager.submit_answer(
            self.task_id,
            "Persisted dummy answer",
        )

        recovered = (
            self.create_recovery_manager()
        )

        progress = recovered.get_progress()

        self.assertEqual(
            progress["completed_tasks"],
            1,
        )

        record = recovered.get_task_record(
            self.task_id
        )

        self.assertEqual(
            record["answer"],
            "Persisted dummy answer",
        )


    # ========================================================
    # TEST 22 — CSV SYNCHRONIZATION
    # ========================================================

    def test_22_csv_synchronization(self):

        self.manager.start_task(
            self.task_id
        )

        self.manager.submit_answer(
            self.task_id,
            "Dummy recovery answer",
        )

        self.baseline_path.unlink()

        recovered = (
            self.create_recovery_manager()
        )

        recovered.export_baseline()

        self.assertTrue(
            self.baseline_path.exists()
        )

        exported = pd.read_csv(
            self.baseline_path
        )

        self.assertEqual(
            len(exported),
            1,
        )


    # ========================================================
    # TEST 23 — INTERRUPTION REASON VALIDATION
    # ========================================================

    def test_23_interruption_reason(self):

        self.manager.start_task(
            self.task_id
        )

        with self.assertRaises(ValueError):

            self.manager.pause_task(
                self.task_id,
                "",
            )


    # ========================================================
    # TEST 24 — FULL ASSESSMENT COMPLETION
    # ========================================================

    def test_24_full_assessment_completion(self):

        for _ in range(50):

            task_id = (
                self.manager.get_next_task_id()
            )

            self.manager.start_task(task_id)

            self.manager.submit_answer(
                task_id,
                "Dummy automated test answer",
            )

        progress = self.manager.get_progress()

        self.assertEqual(
            progress["completed_tasks"],
            50,
        )

        self.assertEqual(
            progress["remaining_tasks"],
            0,
        )

        self.assertEqual(
            progress["completion_percentage"],
            100.0,
        )

        self.assertIsNone(
            self.manager.get_next_task_id()
        )

        exported = pd.read_csv(
            self.baseline_path
        )

        self.assertEqual(
            len(exported),
            50,
        )

        self.assertTrue(
            exported["task_id"].is_unique
        )


# ============================================================
# EXECUTE TEST SUITE
# ============================================================

if __name__ == "__main__":

    unittest.main(
        verbosity=2
    )

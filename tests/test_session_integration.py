
import sys
import tempfile
import unittest
import hashlib

from pathlib import Path

import pandas as pd


ROOT_DIR = Path(__file__).resolve().parent.parent

if str(ROOT_DIR) not in sys.path:

    sys.path.insert(0, str(ROOT_DIR))


from src.baseline_manager import (
    BaselineManager,
    SESSION_PATH,
    BASELINE_PATH,
)

from src.session_guard import SessionConflictError


def fingerprint(path):

    if not path.exists():

        return None

    return hashlib.sha256(
        path.read_bytes()
    ).hexdigest()


def create_dummy_tasks():

    rows = []

    for number in range(1, 51):

        rows.append({
            "task_id": f"TEST{number:03d}",
            "category": "integration_testing",
            "difficulty": "easy",
            "task_description": "Dummy task",
            "input_data": "Dummy input",
            "answer_type": "textual",
            "risk_level": "low",
        })

    return pd.DataFrame(rows).set_index("task_id")


class TestSessionIntegration(unittest.TestCase):

    @classmethod
    def setUpClass(cls):

        cls.session_hash = fingerprint(SESSION_PATH)

        cls.baseline_hash = fingerprint(BASELINE_PATH)


    @classmethod
    def tearDownClass(cls):

        if fingerprint(SESSION_PATH) != cls.session_hash:

            raise AssertionError(
                "Research session was modified."
            )

        if fingerprint(BASELINE_PATH) != cls.baseline_hash:

            raise AssertionError(
                "Research baseline was modified."
            )

        print("\nResearch record protection: PASSED")


    def setUp(self):

        self.temp_dir = tempfile.TemporaryDirectory()

        self.addCleanup(self.temp_dir.cleanup)

        self.test_dir = Path(self.temp_dir.name)

        self.session_path = (
            self.test_dir / "session.json"
        )

        self.baseline_path = (
            self.test_dir / "baseline.csv"
        )

        self.manager_a = self.create_manager()

        self.task_id = (
            self.manager_a.get_next_task_id()
        )


    def create_manager(self):

        manager = BaselineManager(
            session_path=self.session_path,
            baseline_path=self.baseline_path,
        )

        manager.tasks = create_dummy_tasks()

        manager.dataset_hash = (
            "INTEGRATION_TEST_DATASET"
        )

        manager.initialize_session()

        return manager


    def test_01_initial_revision(self):

        self.assertEqual(
            self.manager_a.session["revision"],
            1,
        )


    def test_02_revision_increment(self):

        previous_revision = (
            self.manager_a.session["revision"]
        )

        self.manager_a.start_task(self.task_id)

        self.assertEqual(
            self.manager_a.session["revision"],
            previous_revision + 1,
        )


    def test_03_stale_task_start_rejected(self):

        manager_b = self.create_manager()

        self.manager_a.start_task(self.task_id)

        with self.assertRaises(SessionConflictError):

            manager_b.start_task(self.task_id)


    def test_04_stale_draft_rejected(self):

        self.manager_a.start_task(self.task_id)

        manager_b = self.create_manager()

        self.manager_a.save_draft(
            self.task_id,
            "Latest saved answer",
        )

        with self.assertRaises(SessionConflictError):

            manager_b.save_draft(
                self.task_id,
                "Outdated answer",
            )


    def test_05_newer_draft_preserved(self):

        self.manager_a.start_task(self.task_id)

        manager_b = self.create_manager()

        self.manager_a.save_draft(
            self.task_id,
            "Authoritative answer",
        )

        with self.assertRaises(SessionConflictError):

            manager_b.save_draft(
                self.task_id,
                "Conflicting answer",
            )

        recovered = self.create_manager()

        record = recovered.get_task_record(
            self.task_id
        )

        self.assertEqual(
            record["answer"],
            "Authoritative answer",
        )


    def test_06_stale_submission_rejected(self):

        self.manager_a.start_task(self.task_id)

        manager_b = self.create_manager()

        self.manager_a.submit_answer(
            self.task_id,
            "Original final answer",
        )

        with self.assertRaises(SessionConflictError):

            manager_b.submit_answer(
                self.task_id,
                "Conflicting final answer",
            )


    def test_07_completed_answer_preserved(self):

        self.manager_a.start_task(self.task_id)

        manager_b = self.create_manager()

        self.manager_a.submit_answer(
            self.task_id,
            "Protected final answer",
        )

        with self.assertRaises(SessionConflictError):

            manager_b.submit_answer(
                self.task_id,
                "Attempted replacement",
            )

        exported = pd.read_csv(
            self.baseline_path,
            dtype=str,
            keep_default_na=False,
        )

        self.assertEqual(len(exported), 1)

        self.assertEqual(
            exported.iloc[0]["human_answer"],
            "Protected final answer",
        )


    def test_08_stale_csv_export_rejected(self):

        self.manager_a.start_task(self.task_id)

        manager_b = self.create_manager()

        self.manager_a.submit_answer(
            self.task_id,
            "Completed answer",
        )

        with self.assertRaises(SessionConflictError):

            manager_b.export_baseline()


    def test_09_current_csv_export_allowed(self):

        self.manager_a.start_task(self.task_id)

        self.manager_a.submit_answer(
            self.task_id,
            "Completed answer",
        )

        exported = self.manager_a.export_baseline()

        self.assertEqual(len(exported), 1)


    def test_10_conflict_reloads_saved_state(self):

        self.manager_a.start_task(self.task_id)

        manager_b = self.create_manager()

        self.manager_a.save_draft(
            self.task_id,
            "Current saved draft",
        )

        with self.assertRaises(SessionConflictError):

            manager_b.save_draft(
                self.task_id,
                "Rejected draft",
            )

        record = manager_b.get_task_record(
            self.task_id
        )

        self.assertEqual(
            record["answer"],
            "Current saved draft",
        )

        self.assertEqual(
            manager_b.session["revision"],
            self.manager_a.session["revision"],
        )


if __name__ == "__main__":

    unittest.main(verbosity=2)


import copy
import json
import sys
import tempfile
import unittest

from pathlib import Path


ROOT_DIR = Path(__file__).resolve().parent.parent

if str(ROOT_DIR) not in sys.path:

    sys.path.insert(0, str(ROOT_DIR))


from src.session_guard import (
    SessionGuard,
    SessionConflictError,
)


def write_json(path, data):

    path.write_text(
        json.dumps(data, indent=4),
        encoding="utf-8",
    )


class TestSessionGuard(unittest.TestCase):

    def setUp(self):

        self.temp_dir = tempfile.TemporaryDirectory()

        self.addCleanup(self.temp_dir.cleanup)

        self.path = (
            Path(self.temp_dir.name) / "session.json"
        )

        self.guard = SessionGuard(self.path)

        self.session = {
            "session_id": "TEST_SESSION",
            "revision": 0,
            "answer": "",
        }


    def test_01_initial_save(self):

        revision = self.guard.protected_save(
            self.session,
            write_json,
        )

        self.assertEqual(revision, 1)

        self.assertTrue(self.path.exists())


    def test_02_revision_increment(self):

        self.guard.protected_save(
            self.session,
            write_json,
        )

        revision = self.guard.protected_save(
            self.session,
            write_json,
        )

        self.assertEqual(revision, 2)


    def test_03_stale_session_rejected(self):

        self.guard.protected_save(
            self.session,
            write_json,
        )

        stale_session = copy.deepcopy(
            self.session
        )

        self.session["answer"] = "New answer"

        self.guard.protected_save(
            self.session,
            write_json,
        )

        with self.assertRaises(SessionConflictError):

            self.guard.protected_save(
                stale_session,
                write_json,
            )


    def test_04_newer_answer_preserved(self):

        self.guard.protected_save(
            self.session,
            write_json,
        )

        stale_session = copy.deepcopy(
            self.session
        )

        self.session["answer"] = "Correct saved answer"

        self.guard.protected_save(
            self.session,
            write_json,
        )

        stale_session["answer"] = "Outdated answer"

        with self.assertRaises(SessionConflictError):

            self.guard.protected_save(
                stale_session,
                write_json,
            )

        saved = self.guard.read_current_session()

        self.assertEqual(
            saved["answer"],
            "Correct saved answer",
        )


    def test_05_different_session_rejected(self):

        self.guard.protected_save(
            self.session,
            write_json,
        )

        different_session = {
            "session_id": "OTHER_SESSION",
            "revision": 0,
        }

        with self.assertRaises(SessionConflictError):

            self.guard.protected_save(
                different_session,
                write_json,
            )


    def test_06_legacy_session_compatibility(self):

        legacy_session = {
            "session_id": "LEGACY_SESSION",
            "answer": "Existing answer",
        }

        write_json(
            self.path,
            legacy_session,
        )

        revision = self.guard.protected_save(
            legacy_session,
            write_json,
        )

        self.assertEqual(revision, 1)


    def test_07_missing_session_rejected(self):

        self.guard.protected_save(
            self.session,
            write_json,
        )

        self.path.unlink()

        with self.assertRaises(SessionConflictError):

            self.guard.protected_save(
                self.session,
                write_json,
            )


    def test_08_stale_export_rejected(self):

        self.guard.protected_save(
            self.session,
            write_json,
        )

        stale_session = copy.deepcopy(
            self.session
        )

        self.guard.protected_save(
            self.session,
            write_json,
        )

        with self.assertRaises(SessionConflictError):

            self.guard.protected_export(
                stale_session,
                lambda: "Export completed",
            )


    def test_09_current_export_allowed(self):

        self.guard.protected_save(
            self.session,
            write_json,
        )

        result = self.guard.protected_export(
            self.session,
            lambda: "Export completed",
        )

        self.assertEqual(
            result,
            "Export completed",
        )


if __name__ == "__main__":

    unittest.main(verbosity=2)

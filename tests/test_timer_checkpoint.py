
import sys
import unittest

from pathlib import Path


ROOT_DIR = Path(__file__).resolve().parent.parent

if str(ROOT_DIR) not in sys.path:

    sys.path.insert(0, str(ROOT_DIR))


from src.timer_checkpoint import (
    initialize_timing_fields,
    create_checkpoint,
    checkpoint_due,
    record_intentional_pause,
    recover_interrupted_timer,
    mark_timing_flag,
)


class TestTimerCheckpoint(unittest.TestCase):

    def setUp(self):

        self.record = {
            "status": "in_progress",
            "active_seconds": 0.0,
            "running_since": 1000.0,
            "interruptions": [],
        }

        initialize_timing_fields(self.record)


    def test_01_default_timing_fields(self):

        self.assertEqual(
            self.record["timing_reliability"],
            "reliable",
        )

        self.assertEqual(
            self.record["checkpoint_elapsed_seconds"],
            0.0,
        )


    def test_02_checkpoint_creation(self):

        create_checkpoint(
            self.record,
            elapsed_seconds=30.0,
            current_epoch=1030.0,
        )

        self.assertEqual(
            self.record["checkpoint_elapsed_seconds"],
            30.0,
        )

        self.assertEqual(
            self.record["last_checkpoint_epoch"],
            1030.0,
        )


    def test_03_checkpoint_not_due(self):

        create_checkpoint(
            self.record,
            30.0,
            1030.0,
        )

        self.assertFalse(
            checkpoint_due(
                self.record,
                1033.0,
            )
        )


    def test_04_checkpoint_due(self):

        create_checkpoint(
            self.record,
            30.0,
            1030.0,
        )

        self.assertTrue(
            checkpoint_due(
                self.record,
                1035.0,
            )
        )


    def test_05_paused_checkpoint_disabled(self):

        self.record["status"] = "paused"

        self.assertFalse(
            checkpoint_due(
                self.record,
                1050.0,
            )
        )


    def test_06_intentional_pause_flag(self):

        record_intentional_pause(
            self.record
        )

        self.assertEqual(
            self.record["timing_reliability"],
            "interrupted",
        )


    def test_07_unexpected_recovery(self):

        create_checkpoint(
            self.record,
            180.0,
            1180.0,
        )

        recover_interrupted_timer(
            self.record,
            current_epoch=2980.0,
        )

        self.assertEqual(
            self.record["status"],
            "paused",
        )

        self.assertEqual(
            self.record["active_seconds"],
            180.0,
        )

        self.assertIsNone(
            self.record["running_since"]
        )


    def test_08_uncertain_interval_recorded(self):

        create_checkpoint(
            self.record,
            180.0,
            1180.0,
        )

        recover_interrupted_timer(
            self.record,
            current_epoch=2980.0,
        )

        interruption = (
            self.record["interruptions"][-1]
        )

        self.assertEqual(
            interruption[
                "uncertain_interval_seconds"
            ],
            1800.0,
        )


    def test_09_recovery_reliability_flag(self):

        recover_interrupted_timer(
            self.record,
            current_epoch=1200.0,
        )

        self.assertEqual(
            self.record["timing_reliability"],
            "uncertain",
        )


    def test_10_clock_anomaly(self):

        create_checkpoint(
            self.record,
            30.0,
            1030.0,
        )

        create_checkpoint(
            self.record,
            20.0,
            1020.0,
        )

        self.assertEqual(
            self.record["timing_reliability"],
            "uncertain",
        )

        self.assertEqual(
            self.record["checkpoint_elapsed_seconds"],
            30.0,
        )


    def test_11_uncertainty_not_downgraded(self):

        mark_timing_flag(
            self.record,
            "test_anomaly",
            "Test uncertainty",
        )

        record_intentional_pause(
            self.record
        )

        self.assertEqual(
            self.record["timing_reliability"],
            "uncertain",
        )


    def test_12_legacy_record_compatibility(self):

        legacy_record = {
            "status": "in_progress",
            "active_seconds": 45.0,
        }

        initialize_timing_fields(
            legacy_record
        )

        self.assertEqual(
            legacy_record[
                "checkpoint_elapsed_seconds"
            ],
            45.0,
        )


    def test_13_invalid_elapsed_time(self):

        with self.assertRaises(ValueError):

            create_checkpoint(
                self.record,
                -10.0,
                1000.0,
            )


    def test_14_completed_task_recovery_rejected(self):

        self.record["status"] = "completed"

        with self.assertRaises(ValueError):

            recover_interrupted_timer(
                self.record
            )


if __name__ == "__main__":

    unittest.main(verbosity=2)

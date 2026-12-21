
import json
import hashlib
import random
import uuid
import time
import os

from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

try:
    from .verify_frozen_dataset import verify_frozen_dataset
    from .session_guard import SessionGuard
except ImportError:
    from verify_frozen_dataset import verify_frozen_dataset
    from session_guard import SessionGuard

# ============================================================
# PROJECT CONFIGURATION
# ============================================================

ROOT_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = ROOT_DIR / "data"

FROZEN_DIR = DATA_DIR / "versions" / "v2"

SESSION_DIR = DATA_DIR / "baseline_sessions"

SESSION_PATH = SESSION_DIR / "human_baseline_session.json"

BASELINE_PATH = DATA_DIR / "human_baseline.csv"

DATASET_PATH = FROZEN_DIR / "research_tasks.csv"

DATASET_VERSION = "2.0"

RESEARCH_SEED = 42

EXPECTED_TASK_COUNT = 50

PARTICIPANT_ID = "H001"

EXPECTED_DATASET_HASH = (
    "851d859b34624e938ee2c12f438fb00fb"
    "7f69433eb14eb9f6019a0fa2994012f"
)


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def utc_now():

    return datetime.now(
        timezone.utc
    ).isoformat()


def calculate_hash(file_path):

    return hashlib.sha256(
        file_path.read_bytes()
    ).hexdigest()


def atomic_write_json(file_path, data):

    file_path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    temp_path = file_path.with_suffix(
        ".json.tmp"
    )

    temp_path.write_text(
        json.dumps(
            data,
            indent=4,
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )

    os.replace(temp_path, file_path)


# ============================================================
# BASELINE MANAGER
# ============================================================

class BaselineManager:

    def __init__(
        self,
        session_path=SESSION_PATH,
        baseline_path=BASELINE_PATH,
    ):

        self.session_path = Path(session_path)

        self.baseline_path = Path(baseline_path)

        self.session = None

        self.tasks = None

        self.dataset_hash = None

        self.session_guard = SessionGuard(
            self.session_path
        )

    # ========================================================
    # DATASET LOADING
    # ========================================================

    def load_dataset(self):

        integrity_report = verify_frozen_dataset()

        if integrity_report["status"] != "PASSED":

            raise RuntimeError(
                "Frozen dataset integrity verification failed."
            )

        dataset_bytes = DATASET_PATH.read_bytes()

        self.dataset_hash = hashlib.sha256(
            dataset_bytes
        ).hexdigest()

        if self.dataset_hash != EXPECTED_DATASET_HASH:

            raise RuntimeError(
                "Research dataset fingerprint mismatch."
            )

        from io import BytesIO

        self.tasks = pd.read_csv(
            BytesIO(dataset_bytes),
            dtype=str,
            keep_default_na=False,
        )

        if len(self.tasks) != EXPECTED_TASK_COUNT:

            raise ValueError(
                "Expected exactly 50 research tasks."
            )

        if not self.tasks["task_id"].is_unique:

            raise ValueError(
                "Duplicate task identifiers detected."
            )

        self.tasks = self.tasks.set_index(
            "task_id"
        )

        return self.tasks


    # ========================================================
    # SESSION INITIALIZATION
    # ========================================================

    def initialize_session(self):

        if self.tasks is None:

            self.load_dataset()

        if self.session_path.exists():

            return self.load_session()

        if self.baseline_path.exists():

            existing = pd.read_csv(
                self.baseline_path,
                dtype=str,
                keep_default_na=False,
            )

            if not existing.empty:

                raise RuntimeError(
                    "Existing baseline answers detected "
                    "without a matching session. "
                    "Inspect the records before continuing."
                )

        task_order = sorted(
            self.tasks.index.tolist()
        )

        random.Random(
            RESEARCH_SEED
        ).shuffle(task_order)

        task_records = {}

        for task_id in task_order:

            task_records[task_id] = {
                "status": "not_started",
                "answer": "",
                "notes": "",
                "started_at": None,
                "completed_at": None,
                "active_seconds": 0.0,
                "running_since": None,
                "interruptions": [],
                "draft_saved_at": None,
            }

        self.session = {
            "session_id": str(uuid.uuid4()),
            "revision": 0,
            "participant_id": PARTICIPANT_ID,
            "dataset_version": DATASET_VERSION,
            "dataset_sha256": self.dataset_hash,
            "random_seed": RESEARCH_SEED,
            "created_at": utc_now(),
            "updated_at": utc_now(),
            "task_order": task_order,
            "tasks": task_records,
        }

        self.save_session()

        return self.session


    # ========================================================
    # SESSION LOADING
    # ========================================================

    def load_session(self):

        if self.tasks is None:

            self.load_dataset()

        self.session = json.loads(
            self.session_path.read_text(
                encoding="utf-8-sig"
            )
        )

        if self.session["dataset_version"] != DATASET_VERSION:

            raise ValueError(
                "Session dataset version mismatch."
            )

        if self.session["dataset_sha256"] != self.dataset_hash:

            raise ValueError(
                "Session dataset fingerprint mismatch."
            )

        task_order = self.session["task_order"]

        expected_order = sorted(
            self.tasks.index.tolist()
        )

        random.Random(
            RESEARCH_SEED
        ).shuffle(expected_order)

        if task_order != expected_order:

            raise ValueError(
                "Session task order does not match "
                "the expected randomized sequence."
            )

        if set(self.session["tasks"]) != set(expected_order):

            raise ValueError(
                "Session task records do not match dataset."
            )

        return self.session


    # ========================================================
    # SESSION PERSISTENCE
    # ========================================================

    def save_session(self):

        if self.session is None:

            raise RuntimeError(
                "No baseline session is loaded."
            )

        self.session["updated_at"] = utc_now()

        try:

            self.session_guard.protected_save(
                self.session,
                atomic_write_json,
        )

        except Exception:

            # Discard uncommitted in-memory changes.
            # Reload the authoritative saved session.
            self.session = None

            if self.session_path.exists():

                self.load_session()

            raise

    # ========================================================
    # TASK MANAGEMENT
    # ========================================================

    def get_next_task_id(self):

        for task_id in self.session["task_order"]:

            record = self.session["tasks"][task_id]

            if record["status"] != "completed":

                return task_id

        return None


    def get_task(self, task_id):

        record = self.session["tasks"][task_id]

        if record["status"] not in (
            "in_progress",
            "paused",
        ):

            raise RuntimeError(
                "Start the task before accessing its content."
            )

        task = self.tasks.loc[task_id].to_dict()

        task["task_id"] = task_id

        return task


    def get_task_record(self, task_id):

        return self.session["tasks"][task_id]


    # ========================================================
    # TIMER MANAGEMENT
    # ========================================================

    def get_elapsed_seconds(self, task_id):

        record = self.get_task_record(task_id)

        elapsed = float(
            record["active_seconds"]
        )

        if record["running_since"] is not None:

            elapsed += max(
                0.0,
                time.time() - record["running_since"],
            )

        return round(elapsed, 3)


    def stop_timer(self, task_id):

        record = self.get_task_record(task_id)

        if record["running_since"] is not None:

            record["active_seconds"] = (
                self.get_elapsed_seconds(task_id)
            )

            record["running_since"] = None


    # ========================================================
    # START TASK
    # ========================================================

    def start_task(self, task_id):

        if task_id != self.get_next_task_id():

            raise ValueError(
                "Tasks must follow the assigned sequence."
            )

        record = self.get_task_record(task_id)

        if record["status"] != "not_started":

            raise ValueError(
                "Task has already been started."
            )

        record["status"] = "in_progress"

        record["started_at"] = utc_now()

        record["running_since"] = time.time()

        self.save_session()

        return self.get_task(task_id)


    # ========================================================
    # SAVE DRAFT
    # ========================================================

    def save_draft(
        self,
        task_id,
        answer,
        notes="",
    ):

        record = self.get_task_record(task_id)

        if record["status"] not in (
            "in_progress",
            "paused",
        ):

            raise ValueError(
                "Drafts can only be saved for active tasks."
            )

        record["answer"] = str(answer)

        record["notes"] = str(notes)

        record["draft_saved_at"] = utc_now()

        self.save_session()


    # ========================================================
    # PAUSE TASK
    # ========================================================

    def pause_task(
        self,
        task_id,
        reason,
        answer=None,
        notes=None,
    ):

        record = self.get_task_record(task_id)

        if record["status"] != "in_progress":

            raise ValueError(
                "Only an active task can be paused."
            )

        if not str(reason).strip():

            raise ValueError(
                "An interruption reason is required."
            )

        if answer is not None:

            record["answer"] = str(answer)

        if notes is not None:

            record["notes"] = str(notes)

        self.stop_timer(task_id)

        record["status"] = "paused"

        record["interruptions"].append({
            "paused_at": utc_now(),
            "resumed_at": None,
            "reason": str(reason),
        })

        self.save_session()


    # ========================================================
    # RESUME TASK
    # ========================================================

    def resume_task(self, task_id):

        record = self.get_task_record(task_id)

        if record["status"] != "paused":

            raise ValueError(
                "Only paused tasks can be resumed."
            )

        if record["interruptions"]:

            record["interruptions"][-1][
                "resumed_at"
            ] = utc_now()

        record["status"] = "in_progress"

        record["running_since"] = time.time()

        self.save_session()


    # ========================================================
    # SUBMIT ANSWER
    # ========================================================

    def submit_answer(
        self,
        task_id,
        answer,
        notes="",
    ):

        if task_id != self.get_next_task_id():

            raise ValueError(
                "Task is not the current assigned task."
            )

        record = self.get_task_record(task_id)

        if record["status"] != "in_progress":

            raise ValueError(
                "Task must be active before submission."
            )

        if not str(answer).strip():

            raise ValueError(
                "An answer is required. If unable to solve "
                "the task, explicitly record that outcome."
            )

        self.stop_timer(task_id)

        record["answer"] = str(answer)

        record["notes"] = str(notes)

        record["status"] = "completed"

        record["completed_at"] = utc_now()

        self.save_session()

        self.export_baseline()

        return record


    # ========================================================
    # PROGRESS TRACKING
    # ========================================================

    def get_progress(self):

        records = self.session["tasks"]

        completed = sum(
            record["status"] == "completed"
            for record in records.values()
        )

        total = len(records)

        total_seconds = sum(
            self.get_elapsed_seconds(task_id)
            for task_id in records
        )

        return {
            "total_tasks": total,
            "completed_tasks": completed,
            "remaining_tasks": total - completed,
            "completion_percentage": round(
                completed / total * 100,
                2,
            ),
            "total_active_seconds": round(
                total_seconds,
                3,
            ),
            "next_task_id": self.get_next_task_id(),
        }


    # ========================================================
    # CSV EXPORT
    # ========================================================

    def export_baseline(self):

        if self.session is None:

            raise RuntimeError(
                "No baseline session is loaded."
            )

        return self.session_guard.protected_export(
            self.session,
            self._export_baseline_unlocked,
        )


    def _export_baseline_unlocked(self):

        rows = []

        for position, task_id in enumerate(
            self.session["task_order"],
            start=1,
        ):

            record = self.get_task_record(task_id)

            if record["status"] != "completed":

                continue

            task = self.tasks.loc[task_id]

            rows.append({
                "task_id": task_id,

                "human_answer": record["answer"],

                "completion_time_seconds": round(
                    record["active_seconds"],
                    3,
                ),

                "completed_at": record["completed_at"],

                "notes": record["notes"],

                "participant_id":
                    self.session["participant_id"],

                "session_id":
                    self.session["session_id"],

                "dataset_version": DATASET_VERSION,

                "dataset_sha256": self.dataset_hash,

                "task_order": position,

                "category": task["category"],

                "difficulty": task["difficulty"],

                "started_at": record["started_at"],

                "interruption_count": len(
                    record["interruptions"]
                ),

                "interruptions": json.dumps(
                    record["interruptions"],
                    ensure_ascii=False,
                ),
            })

        columns = [
            "task_id",
            "human_answer",
            "completion_time_seconds",
            "completed_at",
            "notes",
            "participant_id",
            "session_id",
            "dataset_version",
            "dataset_sha256",
            "task_order",
            "category",
            "difficulty",
            "started_at",
            "interruption_count",
            "interruptions",
        ]

        baseline = pd.DataFrame(
            rows,
            columns=columns,
        )

        self.baseline_path.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        temp_path = self.baseline_path.with_suffix(
            ".csv.tmp"
        )

        baseline.to_csv(
            temp_path,
            index=False,
            encoding="utf-8-sig",
        )

        os.replace(
            temp_path,
            self.baseline_path,
        )

        return baseline


# ============================================================
# READ-ONLY COMMAND LINE TEST
# ============================================================

if __name__ == "__main__":

    print("=" * 60)
    print("AI RELIABILITY RESEARCH - BASELINE MANAGER")
    print("=" * 60)

    manager = BaselineManager()

    manager.load_dataset()

    print("\nBASELINE MANAGER CONFIGURATION")
    print("-" * 60)

    print(f"Dataset version: {DATASET_VERSION}")
    print(f"Research tasks: {len(manager.tasks)}")
    print(f"Participant ID: {PARTICIPANT_ID}")
    print(f"Random seed: {RESEARCH_SEED}")
    print(f"Dataset SHA256: {manager.dataset_hash}")

    print(f"Session exists: {SESSION_PATH.exists()}")

    print("\nStatus: BASELINE MANAGER READY")

    print(
        "Read-only test completed. "
        "No baseline answers or sessions created."
    )

    print("=" * 60)


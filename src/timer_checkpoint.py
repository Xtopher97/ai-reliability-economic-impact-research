
import math
import time

from datetime import datetime, timezone


# ============================================================
# TIMER CONFIGURATION
# ============================================================

CHECKPOINT_INTERVAL_SECONDS = 5

TIMING_RELIABLE = "reliable"

TIMING_INTERRUPTED = "interrupted"

TIMING_UNCERTAIN = "uncertain"


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def utc_now():

    return datetime.now(
        timezone.utc
    ).isoformat()


def initialize_timing_fields(record):

    record.setdefault(
        "checkpoint_elapsed_seconds",
        float(record.get("active_seconds", 0.0)),
    )

    record.setdefault(
        "last_checkpoint_at",
        None,
    )

    record.setdefault(
        "last_checkpoint_epoch",
        None,
    )

    record.setdefault(
        "timing_reliability",
        TIMING_RELIABLE,
    )

    record.setdefault(
        "timing_flags",
        [],
    )

    return record


# ============================================================
# TIMING RELIABILITY
# ============================================================

def mark_timing_flag(
    record,
    flag,
    details,
    reliability=TIMING_UNCERTAIN,
):

    initialize_timing_fields(record)

    record["timing_flags"].append({
        "flag": flag,
        "details": details,
        "recorded_at": utc_now(),
    })

    current = record["timing_reliability"]

    if reliability == TIMING_UNCERTAIN:

        record["timing_reliability"] = (
            TIMING_UNCERTAIN
        )

    elif (
        reliability == TIMING_INTERRUPTED
        and current == TIMING_RELIABLE
    ):

        record["timing_reliability"] = (
            TIMING_INTERRUPTED
        )

    return record


# ============================================================
# CHECKPOINT CREATION
# ============================================================

def create_checkpoint(
    record,
    elapsed_seconds,
    current_epoch=None,
):

    initialize_timing_fields(record)

    if current_epoch is None:

        current_epoch = time.time()

    elapsed_seconds = float(elapsed_seconds)

    if (
        not math.isfinite(elapsed_seconds)
        or elapsed_seconds < 0
    ):

        raise ValueError(
            "Invalid elapsed time."
        )

    previous_elapsed = float(
        record["checkpoint_elapsed_seconds"]
    )

    previous_epoch = record[
        "last_checkpoint_epoch"
    ]

    clock_anomaly = (
        previous_epoch is not None
        and current_epoch < previous_epoch
    )

    elapsed_anomaly = (
        elapsed_seconds < previous_elapsed
    )

    if clock_anomaly or elapsed_anomaly:

        mark_timing_flag(
            record,
            flag="clock_anomaly",
            details=(
                "Clock or elapsed time moved backward."
            ),
        )

        elapsed_seconds = max(
            elapsed_seconds,
            previous_elapsed,
        )

    record["checkpoint_elapsed_seconds"] = round(
        elapsed_seconds,
        3,
    )

    record["last_checkpoint_epoch"] = (
        current_epoch
    )

    record["last_checkpoint_at"] = (
        datetime.fromtimestamp(
            current_epoch,
            timezone.utc,
        ).isoformat()
    )

    return record


# ============================================================
# CHECKPOINT INTERVAL
# ============================================================

def checkpoint_due(
    record,
    current_epoch=None,
):

    initialize_timing_fields(record)

    if record.get("status") != "in_progress":

        return False

    if current_epoch is None:

        current_epoch = time.time()

    previous_epoch = record[
        "last_checkpoint_epoch"
    ]

    if previous_epoch is None:

        return True

    elapsed = current_epoch - previous_epoch

    if elapsed < 0:

        return True

    return (
        elapsed >= CHECKPOINT_INTERVAL_SECONDS
    )


# ============================================================
# INTENTIONAL INTERRUPTION
# ============================================================

def record_intentional_pause(record):

    initialize_timing_fields(record)

    if record["timing_reliability"] == TIMING_RELIABLE:

        record["timing_reliability"] = (
            TIMING_INTERRUPTED
        )

    return record


# ============================================================
# UNEXPECTED INTERRUPTION RECOVERY
# ============================================================

def recover_interrupted_timer(
    record,
    current_epoch=None,
):

    initialize_timing_fields(record)

    if record.get("status") != "in_progress":

        raise ValueError(
            "Only active tasks require timer recovery."
        )

    if current_epoch is None:

        current_epoch = time.time()

    checkpoint_epoch = record[
        "last_checkpoint_epoch"
    ]

    checkpoint_elapsed = float(
        record["checkpoint_elapsed_seconds"]
    )

    previous_active_seconds = float(
        record.get("active_seconds", 0.0)
    )

    recovered_seconds = max(
        checkpoint_elapsed,
        previous_active_seconds,
    )

    if checkpoint_epoch is not None:

        uncertain_interval = round(
            max(
                0.0,
                current_epoch - checkpoint_epoch,
            ),
            3,
        )

    else:

        uncertain_interval = None

    recovered_at = datetime.fromtimestamp(
        current_epoch,
        timezone.utc,
    ).isoformat()

    record["active_seconds"] = round(
        recovered_seconds,
        3,
    )

    record["running_since"] = None

    record["status"] = "paused"

    record.setdefault(
        "interruptions",
        [],
    ).append({
        "paused_at": recovered_at,
        "resumed_at": None,
        "reason": "Unexpected application interruption",
        "interruption_type": "unexpected",
        "last_checkpoint_at":
            record["last_checkpoint_at"],
        "uncertain_interval_seconds":
            uncertain_interval,
    })

    mark_timing_flag(
        record,
        flag="unexpected_interruption",
        details=(
            "Recovered the last persisted timer "
            "checkpoint. The interval after that "
            "checkpoint could not be verified."
        ),
    )

    return record

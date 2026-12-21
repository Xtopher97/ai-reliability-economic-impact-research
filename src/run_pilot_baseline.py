
import csv
import hashlib
import random
import time
import os

from pathlib import Path
from datetime import datetime, timezone


ROOT_DIR = Path(__file__).resolve().parent.parent

PILOT_PATH = (
    ROOT_DIR / "data" / "versions" / "v2"
    / "pilot_tasks.csv"
)

OUTPUT_PATH = (
    ROOT_DIR / "data" / "pilot_baseline"
    / "human_pilot_results.csv"
)

EXPECTED_HASH = (
    "ad4deede18585ba986672a01e54f21f991"
    "7adc3662a8469afb54ff373e7a4a30"
)

PARTICIPANT_ID = "H001"
RESEARCH_SEED = 42

FIELDS = [
    "task_id",
    "category",
    "difficulty",
    "human_answer",
    "completion_time_seconds",
    "started_at",
    "completed_at",
    "participant_id",
    "dataset_version",
    "dataset_sha256",
    "condition",
    "task_order",
    "timing_reliability",
    "notes",
]


def utc_now():
    return datetime.now(timezone.utc).isoformat()


def load_tasks():

    actual_hash = hashlib.sha256(
        PILOT_PATH.read_bytes()
    ).hexdigest()

    if actual_hash != EXPECTED_HASH:
        raise RuntimeError(
            "Pilot dataset integrity check failed."
        )

    with PILOT_PATH.open(
        encoding="utf-8-sig",
        newline="",
    ) as file:

        tasks = list(csv.DictReader(file))

    if len(tasks) != 5:
        raise RuntimeError(
            "Expected exactly five pilot tasks."
        )

    if len({t["task_id"] for t in tasks}) != 5:
        raise RuntimeError("Duplicate pilot task IDs.")

    tasks.sort(key=lambda task: task["task_id"])

    random.Random(RESEARCH_SEED).shuffle(tasks)

    return tasks


def load_completed():

    if not OUTPUT_PATH.exists():
        return []

    with OUTPUT_PATH.open(
        encoding="utf-8-sig",
        newline="",
    ) as file:

        return list(csv.DictReader(file))


def save_results(rows):

    OUTPUT_PATH.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    temp_path = OUTPUT_PATH.with_suffix(".csv.tmp")

    with temp_path.open(
        "w",
        encoding="utf-8-sig",
        newline="",
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=FIELDS,
        )

        writer.writeheader()
        writer.writerows(rows)

        file.flush()
        os.fsync(file.fileno())

    os.replace(temp_path, OUTPUT_PATH)


def collect_answer():

    print("\nEnter your answer below.")
    print("Type END on a separate line when finished.\n")

    lines = []

    while True:

        line = input()

        if line.strip() == "END":

            answer = "\n".join(lines).strip()

            if answer:
                return answer

            print("Your answer cannot be empty.")

        else:
            lines.append(line)


def main():

    tasks = load_tasks()
    results = load_completed()

    completed_ids = {
        row["task_id"] for row in results
    }

    print("=" * 65)
    print("AI RELIABILITY RESEARCH")
    print("HUMAN BASELINE — PILOT EXPERIMENT")
    print("=" * 65)

    print(f"Participant: {PARTICIPANT_ID}")
    print(f"Completed: {len(results)}/5")
    print("Condition: A — Human only")

    print("\nASSESSMENT RULES")
    print("1. Do not use AI or reference answers.")
    print("2. A basic calculator is permitted.")
    print("3. Do not revise submitted answers.")
    print("4. Record any interruption or timing anomaly.")
    print("5. Complete each task independently.")
    print("6. Use only the supplied task information.")

    consent = input(
        "\nType START to confirm the rules: "
    ).strip()

    if consent != "START":
        print("Assessment cancelled.")
        return

    for position, task in enumerate(tasks, start=1):

        if task["task_id"] in completed_ids:
            continue

        print("\n" + "=" * 65)
        print(f"Progress: {len(results)}/5")

        action = input(
            "Press ENTER to start the next task "
            "or type QUIT: "
        )

        if action.strip().upper() == "QUIT":
            break

        started_at = utc_now()
        start_time = time.perf_counter()

        print("\nTask ID:", task["task_id"])
        print("Category:", task["category"])
        print("Difficulty:", task["difficulty"])

        print("\nTASK DESCRIPTION")
        print(task["task_description"])

        print("\nINPUT DATA")
        print(task["input_data"])

        answer = collect_answer()

        elapsed = round(
            time.perf_counter() - start_time,
            3,
        )

        completed_at = utc_now()

        interruption = input(
            "\nDid an interruption or timing anomaly "
            "occur? (y/n): "
        ).strip().lower()

        notes = input(
            "Notes (optional): "
        ).strip()

        reliability = (
            "reliable"
            if interruption == "n"
            else "uncertain"
        )

        if reliability == "uncertain" and not notes:
            notes = "Interruption or anomaly reported."

        record = {
            "task_id": task["task_id"],
            "category": task["category"],
            "difficulty": task["difficulty"],
            "human_answer": answer,
            "completion_time_seconds": elapsed,
            "started_at": started_at,
            "completed_at": completed_at,
            "participant_id": PARTICIPANT_ID,
            "dataset_version": "2.0",
            "dataset_sha256": EXPECTED_HASH,
            "condition": "A",
            "task_order": position,
            "timing_reliability": reliability,
            "notes": notes,
        }

        results.append(record)

        save_results(results)

        completed_ids.add(task["task_id"])

        print("\nAnswer saved successfully.")
        print(f"Completion time: {elapsed:.3f} seconds")
        print(f"Progress: {len(results)}/5")

    print("\n" + "=" * 65)
    print(f"Completed tasks: {len(results)}/5")
    print(f"Results saved to: {OUTPUT_PATH}")

    if len(results) == 5:
        print("PILOT HUMAN BASELINE COMPLETED")


if __name__ == "__main__":

    try:
        main()

    except KeyboardInterrupt:
        print(
            "\nAssessment interrupted. "
            "Previously submitted answers are preserved. "
            "The unfinished task was not saved."
        )

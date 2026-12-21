
import sys
import os
from pathlib import Path

import streamlit as st
from src.session_guard import (
    SessionConflictError,
    SessionLockError,
)

# ============================================================
# PROJECT CONFIGURATION
# ============================================================

ROOT_DIR = Path(__file__).resolve().parent.parent

if str(ROOT_DIR) not in sys.path:

    sys.path.insert(0, str(ROOT_DIR))


from src.baseline_manager import (
    BaselineManager,
    DATASET_VERSION,
    PARTICIPANT_ID,
)

from src.baseline_test_mode import (
    TestModeBaselineManager,
    TEST_PARTICIPANT_ID,
)

TEST_MODE = (
    os.getenv(
        "BASELINE_TEST_MODE",
        "1"
    ) == "1"
)

RESEARCH_ENABLED = (
    os.getenv(
        "BASELINE_RESEARCH_ENABLED",
        "0"
    ) == "1"
)

DISPLAY_PARTICIPANT_ID = (
    TEST_PARTICIPANT_ID
    if TEST_MODE
    else PARTICIPANT_ID
)

# ============================================================
# STREAMLIT CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="AI Reliability Research",
    page_icon="📋",
    layout="wide",
    initial_sidebar_state="expanded",
)
if not TEST_MODE and not RESEARCH_ENABLED:

    st.error(
        "Research mode is not yet authorized. "
        "Complete application testing first."
    )

    st.stop()

# ============================================================
# HELPER FUNCTIONS
# ============================================================

def format_duration(seconds):

    seconds = max(0, int(seconds))

    hours, remainder = divmod(seconds, 3600)

    minutes, seconds = divmod(remainder, 60)

    return f"{hours:02d}:{minutes:02d}:{seconds:02d}"


def show_error(error):

    if isinstance(error, SessionConflictError):

        st.error(
            "Another browser session has saved newer "
            "progress. This page is no longer current."
        )

        st.warning(
            "Your latest unsaved changes may not have "
            "been recorded. Close duplicate browser "
            "tabs and refresh this page."
        )

        st.stop()

    elif isinstance(error, SessionLockError):

        st.warning(
            "The session is temporarily busy. "
            "Please wait and refresh the page."
        )

        st.stop()

    else:

        st.error(str(error))

        st.stop()


# ============================================================
# INITIALIZE APPLICATION
# ============================================================

if "baseline_manager" not in st.session_state:

    try:

        if TEST_MODE:

            manager = TestModeBaselineManager()

        else:

            manager = BaselineManager()

        manager.load_dataset()

        manager.initialize_session()

        recovered_task_id = manager.get_next_task_id()

        # Handle unexpected closure during an active task.
        if recovered_task_id is not None:

            record = manager.get_task_record(
                recovered_task_id
            )

            if record["status"] == "in_progress":

                manager.pause_task(
                    recovered_task_id,
                    reason=(
                        "Application session interrupted. "
                        "Elapsed time may include unattended "
                        "time and requires review."
                    ),
                )

                st.session_state["recovery_warning"] = True

        # Synchronize CSV with authoritative JSON session.
        manager.export_baseline()

        st.session_state["baseline_manager"] = manager

    except Exception as error:

        show_error(error)


manager = st.session_state["baseline_manager"]

progress = manager.get_progress()

task_id = manager.get_next_task_id()


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.header("Research Information")

    if TEST_MODE:

        st.warning("TESTING MODE")

        st.caption(
            "Dummy dataset — excluded from research."
        )

    else:

        st.success("Dataset integrity verified")

    st.write(
        "**Dataset version:** "
        + ("Dummy test dataset" if TEST_MODE else DATASET_VERSION)
    )

    st.write(
        f"**Participant ID:** {DISPLAY_PARTICIPANT_ID}"
    )

    st.write("**Condition:** A — Human Only")

    st.write("**Random seed:** 42")

    st.divider()

    st.subheader("Assessment Progress")

    st.metric(
        "Completed tasks",
        f"{progress['completed_tasks']}/50",
    )

    st.progress(
        progress["completion_percentage"] / 100
    )

    st.write(
        f"{progress['completion_percentage']:.1f}% completed"
    )

    st.metric(
        "Remaining tasks",
        progress["remaining_tasks"],
    )

    st.metric(
        "Total recorded active time",
        format_duration(
            progress["total_active_seconds"]
        ),
    )

    st.divider()

    st.subheader("Assessment Rules")

    st.markdown(
        """
        - Complete tasks independently.
        - Do not use AI assistance.
        - Do not consult reference answers.
        - Record all interruptions.
        - Save drafts regularly.
        - Do not revise submitted answers.
        """
    )

    st.caption(
        "Responses are stored locally. "
        "No AI API requests are made."
    )


# ============================================================
# MAIN HEADER
# ============================================================

if TEST_MODE:

    st.warning(
        "TESTING ENVIRONMENT — All tasks and "
        "answers are excluded from the research study."
    )

st.subheader("Human Baseline Assessment")

st.caption(
    "Condition A — Human-only task completion"
)

col1, col2, col3 = st.columns(3)

with col1:

    st.metric(
        "Completed",
        f"{progress['completed_tasks']}/50",
    )

with col2:

    st.metric(
        "Remaining",
        progress["remaining_tasks"],
    )

with col3:

    st.metric(
        "Progress",
        f"{progress['completion_percentage']:.1f}%",
    )

st.progress(
    progress["completion_percentage"] / 100
)

st.divider()


# ============================================================
# SESSION RECOVERY WARNING
# ============================================================

if st.session_state.get("recovery_warning"):

    st.warning(
        "An active task was recovered from a previous "
        "application session. Its timer has been paused. "
        "The recorded duration may include unattended time. "
        "Document this in your research notes before resuming."
    )


# ============================================================
# ASSESSMENT COMPLETION
# ============================================================

if task_id is None:

    st.success(
        "All 50 research tasks have been completed."
    )

    st.balloons()

    st.metric(
        "Total recorded assessment time",
        format_duration(
            progress["total_active_seconds"]
        ),
    )

    st.write(
        "Your completed responses have been saved to:"
    )

    st.code(str(manager.baseline_path))

    if manager.baseline_path.exists():

        st.download_button(
            label="Download baseline results",
            data=manager.baseline_path.read_bytes(),
            file_name=manager.baseline_path.name,
            mime="text/csv",
        )

    st.stop()


# ============================================================
# CURRENT TASK STATUS
# ============================================================

record = manager.get_task_record(task_id)

task_position = (
    progress["completed_tasks"] + 1
)

st.header(
    f"Research Task {task_position} of 50"
)


# ============================================================
# TASK NOT STARTED
# ============================================================

if record["status"] == "not_started":

    st.info(
        "The next research task is ready. "
        "Its instructions and input data will remain "
        "hidden until you start the task."
    )

    st.write(
        "Make sure you have sufficient uninterrupted "
        "time before starting."
    )

    if st.button(
        "Start Next Task",
        type="primary",
        use_container_width=True,
    ):

        try:

            manager.start_task(task_id)

            st.rerun()

        except (SessionConflictError, SessionLockError) as error:

            show_error(error)

        except Exception as error:

            st.error(str(error))

    st.stop()


# ============================================================
# PAUSED TASK
# ============================================================

if record["status"] == "paused":

    st.warning("This task is currently paused.")

    st.metric(
        "Recorded active time",
        format_duration(
            manager.get_elapsed_seconds(task_id)
        ),
    )

    st.info(
        "Task instructions and answer fields are hidden "
        "while the assessment is paused."
    )

    if record["interruptions"]:

        last_interruption = record["interruptions"][-1]

        st.write(
            "**Interruption reason:** "
            + last_interruption["reason"]
        )

    if st.button(
        "Resume Task",
        type="primary",
        use_container_width=True,
    ):

        try:

            manager.resume_task(task_id)

            st.session_state["recovery_warning"] = False

            st.rerun()

        except Exception as error:

            show_error(error)

    st.stop()


# ============================================================
# ACTIVE TASK
# ============================================================

if record["status"] != "in_progress":

    show_error("Unexpected task status.")


task = manager.get_task(task_id)

col1, col2, col3 = st.columns(3)

with col1:

    st.write(f"**Task ID:** {task_id}")

with col2:

    st.write(
        "**Category:** "
        + task["category"].replace("_", " ").title()
    )

with col3:

    st.write(
        "**Difficulty:** "
        + task["difficulty"].title()
    )


# ============================================================
# LIVE TIMER
# ============================================================

@st.fragment(run_every="1s")
def display_timer():

    elapsed = manager.get_elapsed_seconds(task_id)

    st.metric(
        "Active completion time",
        format_duration(elapsed),
    )


display_timer()

st.divider()


# ============================================================
# TASK INSTRUCTIONS
# ============================================================

st.subheader("Task Instructions")

st.text(task["task_description"])

st.subheader("Input Data")

st.text(task["input_data"])

st.divider()


# ============================================================
# ANSWER AND RESEARCH NOTES
# ============================================================

st.subheader("Your Answer")

answer_key = f"answer_{task_id}"

notes_key = f"notes_{task_id}"

if answer_key not in st.session_state:

    st.session_state[answer_key] = record["answer"]

if notes_key not in st.session_state:

    st.session_state[notes_key] = record["notes"]


answer = st.text_area(
    "Enter your independently produced answer",
    key=answer_key,
    height=300,
    placeholder="Write your answer here...",
)

notes = st.text_area(
    "Research notes",
    key=notes_key,
    height=120,
    placeholder=(
        "Record difficulties, assumptions, "
        "interruptions or permitted tools used."
    ),
)

st.caption(
    "If you cannot solve a task, explicitly record "
    "that outcome instead of leaving the answer blank."
)


# ============================================================
# SAVE DRAFT
# ============================================================

if st.button(
    "Save Draft",
    use_container_width=True,
):

    try:

        manager.save_draft(
            task_id,
            answer,
            notes,
        )

        st.success("Draft saved successfully.")

    except Exception as error:

        st.error(str(error))


# ============================================================
# INTERRUPTION MANAGEMENT
# ============================================================

with st.expander("Pause Task / Record Interruption"):

    interruption_reason = st.text_input(
        "Reason for interruption",
        key=f"interruption_{task_id}",
        placeholder="Describe why you need to pause.",
    )

    if st.button(
        "Pause Task",
        use_container_width=True,
    ):

        try:

            manager.pause_task(
                task_id,
                interruption_reason,
                answer=answer,
                notes=notes,
            )

            st.rerun()

        except Exception as error:

            st.error(str(error))


# ============================================================
# FINAL SUBMISSION
# ============================================================

st.divider()

st.subheader("Final Submission")

st.warning(
    "Submitted answers cannot be edited "
    "through this application."
)

confirmed = st.checkbox(
    "I confirm that this is my final independent answer.",
    key=f"confirmed_{task_id}",
)

if st.button(
    "Submit Final Answer",
    type="primary",
    use_container_width=True,
    disabled=(
        not confirmed
        or not answer.strip()
    ),
):

    try:

        manager.submit_answer(
            task_id,
            answer,
            notes,
        )

        st.session_state.pop(answer_key, None)

        st.session_state.pop(notes_key, None)

        st.rerun()

    except Exception as error:

        st.error(str(error))


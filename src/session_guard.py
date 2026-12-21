
import json

from pathlib import Path

from filelock import FileLock, Timeout


# ============================================================
# SESSION PROTECTION CONFIGURATION
# ============================================================

LOCK_TIMEOUT_SECONDS = 5


# ============================================================
# CUSTOM EXCEPTIONS
# ============================================================

class SessionConflictError(RuntimeError):

    pass


class SessionLockError(RuntimeError):

    pass


# ============================================================
# SESSION GUARD
# ============================================================

class SessionGuard:

    def __init__(self, session_path):

        self.session_path = Path(session_path)

        self.session_path.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        self.lock_path = Path(
            str(self.session_path) + ".lock"
        )

        self.lock = FileLock(
            str(self.lock_path),
            timeout=LOCK_TIMEOUT_SECONDS,
        )


    # ========================================================
    # READ CURRENT SESSION
    # ========================================================

    def read_current_session(self):

        if not self.session_path.exists():

            return None

        return json.loads(
            self.session_path.read_text(
                encoding="utf-8-sig"
            )
        )


    # ========================================================
    # VERIFY SESSION REVISION
    # ========================================================

    def verify_revision(
        self,
        expected_revision,
        expected_session_id,
    ):

        current = self.read_current_session()

        if current is None:

            if expected_revision != 0:

                raise SessionConflictError(
                    "The saved session is missing. "
                    "Reload the application before continuing."
                )

            return 0

        if current.get("session_id") != expected_session_id:

            raise SessionConflictError(
                "A different session already exists. "
                "Reload the application before continuing."
            )

        current_revision = int(
            current.get("revision", 0)
        )

        if current_revision != expected_revision:

            raise SessionConflictError(
                "This browser session is outdated. "
                "Another session has saved newer progress. "
                "Reload the application before continuing."
            )

        return current_revision


    # ========================================================
    # LOCKED SESSION WRITE
    # ========================================================

    def protected_save(
        self,
        session,
        write_function,
    ):

        try:

            with self.lock:

                expected_revision = int(
                    session.get("revision", 0)
                )

                current_revision = self.verify_revision(
                    expected_revision,
                    session["session_id"],
                )

                updated_session = dict(session)

                updated_session["revision"] = (
                    current_revision + 1
                )

                write_function(
                    self.session_path,
                    updated_session,
                )

                session["revision"] = (
                    updated_session["revision"]
                )

                return session["revision"]

        except Timeout as error:

            raise SessionLockError(
                "The session file is currently busy. "
                "Please try again."
            ) from error


    # ========================================================
    # LOCKED EXPORT
    # ========================================================

    def protected_export(
        self,
        session,
        export_function,
    ):

        try:

            with self.lock:

                self.verify_revision(
                    int(session.get("revision", 0)),
                    session["session_id"],
                )

                return export_function()

        except Timeout as error:

            raise SessionLockError(
                "Unable to export because the session "
                "file is currently busy."
            ) from error

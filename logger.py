"""
logger.py
Handles logging of all file operations to a log file.
Each organization run gets a timestamped entry so you can track what happened.
"""

import os
from datetime import datetime
from config import LOG_DIR, LOG_FILE


def ensure_log_dir():
    """Creates the logs directory if it doesn't exist."""
    if not os.path.exists(LOG_DIR):
        os.makedirs(LOG_DIR)


def log_operation(message):
    """Appends a single log message with timestamp."""
    ensure_log_dir()
    log_path = os.path.join(LOG_DIR, LOG_FILE)

    timestamp = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    log_entry = f"[{timestamp}] {message}\n"

    try:
        with open(log_path, "a", encoding="utf-8") as f:
            f.write(log_entry)
    except IOError as e:
        print(f"  [Warning] Could not write to log: {e}")


def log_session_start(target_directory):
    """Logs the start of an organization session."""
    ensure_log_dir()
    log_path = os.path.join(LOG_DIR, LOG_FILE)

    timestamp = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

    try:
        with open(log_path, "a", encoding="utf-8") as f:
            f.write("\n" + "=" * 60 + "\n")
            f.write(f"  Organization Session Started\n")
            f.write(f"  Time: {timestamp}\n")
            f.write(f"  Target: {target_directory}\n")
            f.write("=" * 60 + "\n")
    except IOError as e:
        print(f"  [Warning] Could not write to log: {e}")


def log_session_end(files_moved, files_skipped):
    """Logs the end of an organization session with summary."""
    ensure_log_dir()
    log_path = os.path.join(LOG_DIR, LOG_FILE)

    timestamp = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

    try:
        with open(log_path, "a", encoding="utf-8") as f:
            f.write(f"\n  Session Complete at {timestamp}\n")
            f.write(f"  Files moved: {files_moved}\n")
            f.write(f"  Files skipped: {files_skipped}\n")
            f.write("-" * 60 + "\n")
    except IOError as e:
        print(f"  [Warning] Could not write to log: {e}")


def view_logs():
    """Displays the contents of the log file."""
    log_path = os.path.join(LOG_DIR, LOG_FILE)

    if not os.path.exists(log_path):
        print("\n  No log file found. Run an organization first.")
        return

    try:
        with open(log_path, "r", encoding="utf-8") as f:
            content = f.read()

        if not content.strip():
            print("\n  Log file is empty.")
            return

        print("\n  === Organization Log ===")
        # show only the last 50 lines to avoid flooding the console
        lines = content.strip().split("\n")
        if len(lines) > 50:
            print(f"  (Showing last 50 of {len(lines)} lines)\n")
            lines = lines[-50:]

        for line in lines:
            print(f"  {line}")

    except IOError as e:
        print(f"  Error reading log file: {e}")


def clear_logs():
    """Clears the log file."""
    log_path = os.path.join(LOG_DIR, LOG_FILE)

    try:
        if os.path.exists(log_path):
            with open(log_path, "w", encoding="utf-8") as f:
                f.write("")
            print("  Log file cleared.")
        else:
            print("  No log file to clear.")
    except IOError as e:
        print(f"  Error clearing log: {e}")

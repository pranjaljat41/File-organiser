"""
undo_manager.py
Handles saving and restoring file moves so users can undo an organization.
Stores move history as a JSON file in the logs directory.
"""

import os
import json
import shutil
from config import LOG_DIR, UNDO_FILE
from logger import log_operation


def ensure_log_dir():
    """Creates the logs directory if needed."""
    if not os.path.exists(LOG_DIR):
        os.makedirs(LOG_DIR)


def save_undo_history(move_history):
    """
    Saves the list of file moves to a JSON file.
    Each entry has 'original' (where it was) and 'moved_to' (where it went).
    """
    ensure_log_dir()
    undo_path = os.path.join(LOG_DIR, UNDO_FILE)

    try:
        with open(undo_path, "w", encoding="utf-8") as f:
            json.dump(move_history, f, indent=2)
    except IOError as e:
        print(f"  [Warning] Could not save undo history: {e}")


def load_undo_history():
    """Loads the undo history from the JSON file."""
    undo_path = os.path.join(LOG_DIR, UNDO_FILE)

    if not os.path.exists(undo_path):
        return None

    try:
        with open(undo_path, "r", encoding="utf-8") as f:
            history = json.load(f)
        return history if history else None
    except (IOError, json.JSONDecodeError):
        return None


def undo_last_organization():
    """
    Reverses the last organization by moving files back to their original locations.
    """
    history = load_undo_history()

    if not history:
        print("\n  No undo history found. Nothing to undo.")
        return

    print(f"\n  Found {len(history)} file(s) to restore...")
    print()

    restored = 0
    failed = 0

    for entry in history:
        moved_to = entry["moved_to"]
        original = entry["original"]
        filename = os.path.basename(moved_to)

        try:
            if not os.path.exists(moved_to):
                print(f"    [!] File not found: {filename}")
                failed += 1
                continue

            # move the file back
            shutil.move(moved_to, original)
            print(f"    [<-] Restored: {filename}")
            log_operation(f"Undo: Restored {filename} to original location")
            restored += 1

        except Exception as e:
            print(f"    [!] Failed to restore {filename}: {e}")
            failed += 1

    # clean up empty folders that were created during organization
    if restored > 0:
        _cleanup_empty_folders(history)

    # clear the undo history after using it
    clear_undo_history()

    print()
    print(f"  Undo Complete: {restored} restored, {failed} failed.")


def _cleanup_empty_folders(history):
    """Removes folders that are now empty after undo."""
    # collect unique parent directories
    folders_to_check = set()
    for entry in history:
        parent = os.path.dirname(entry["moved_to"])
        folders_to_check.add(parent)

    for folder in folders_to_check:
        try:
            if os.path.exists(folder) and os.path.isdir(folder):
                if not os.listdir(folder):
                    os.rmdir(folder)
                    print(f"    [x] Removed empty folder: {os.path.basename(folder)}/")
        except OSError:
            pass  # folder not empty or can't be removed, that's fine


def clear_undo_history():
    """Deletes the undo history file."""
    undo_path = os.path.join(LOG_DIR, UNDO_FILE)
    try:
        if os.path.exists(undo_path):
            os.remove(undo_path)
    except IOError:
        pass

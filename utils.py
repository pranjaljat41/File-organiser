"""
utils.py
Utility functions used across the project.
Things like file size formatting, date formatting, colored output, etc.
"""

import os
from datetime import datetime
from pathlib import Path
from config import SKIP_FILES, SKIP_PREFIXES


def format_file_size(size_bytes):
    """Converts bytes to a human-readable string (KB, MB, GB)."""
    if size_bytes < 1024:
        return f"{size_bytes} B"
    elif size_bytes < 1024 * 1024:
        return f"{size_bytes / 1024:.1f} KB"
    elif size_bytes < 1024 * 1024 * 1024:
        return f"{size_bytes / (1024 * 1024):.1f} MB"
    else:
        return f"{size_bytes / (1024 * 1024 * 1024):.2f} GB"


def get_last_modified(filepath):
    """Returns the last modified date of a file as a formatted string."""
    try:
        timestamp = os.path.getmtime(filepath)
        return datetime.fromtimestamp(timestamp).strftime("%d-%m-%Y %H:%M")
    except OSError:
        return "Unknown"


def get_modified_date(filepath):
    """Returns the last modified date as a datetime object."""
    try:
        timestamp = os.path.getmtime(filepath)
        return datetime.fromtimestamp(timestamp)
    except OSError:
        return datetime.now()


def should_skip_file(filename):
    """Checks if a file should be skipped (hidden, system, temp files)."""
    lower_name = filename.lower()

    # skip known system files
    if lower_name in SKIP_FILES:
        return True

    # skip files starting with . or ~
    for prefix in SKIP_PREFIXES:
        if filename.startswith(prefix):
            return True

    return False


def get_unique_filename(destination_folder, filename):
    """
    If a file with the same name already exists in the destination,
    appends a number to avoid overwriting.
    
    Example: report.pdf -> report (1).pdf -> report (2).pdf
    """
    dest_path = Path(destination_folder) / filename

    if not dest_path.exists():
        return dest_path

    # split name and extension
    name_part = dest_path.stem
    ext_part = dest_path.suffix
    counter = 1

    while dest_path.exists():
        new_name = f"{name_part} ({counter}){ext_part}"
        dest_path = Path(destination_folder) / new_name
        counter += 1

    return dest_path


def count_files_in_directory(directory):
    """Counts the number of files (not folders) in a directory."""
    count = 0
    try:
        for item in os.listdir(directory):
            full_path = os.path.join(directory, item)
            if os.path.isfile(full_path) and not should_skip_file(item):
                count += 1
    except PermissionError:
        pass
    return count


def print_header(text):
    """Prints a formatted header for console sections."""
    width = 55
    print("\n" + "=" * width)
    print(f"  {text}")
    print("=" * width)


def print_divider():
    """Prints a simple line divider."""
    print("-" * 55)


def confirm_action(prompt):
    """Asks user for yes/no confirmation."""
    while True:
        choice = input(f"  {prompt} (y/n): ").strip().lower()
        if choice in ("y", "yes"):
            return True
        elif choice in ("n", "no"):
            return False
        else:
            print("  Please enter 'y' or 'n'.")

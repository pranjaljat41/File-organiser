"""
search.py
Search functionality for finding files by extension, name, or size.
"""

import os
from pathlib import Path
from utils import format_file_size, get_last_modified, should_skip_file


def search_by_extension(target_dir, extension):
    """
    Searches for all files with a given extension in the directory.
    Searches recursively through subdirectories too.
    """
    if not extension.startswith("."):
        extension = "." + extension

    extension = extension.lower()
    results = []

    try:
        for root, dirs, files in os.walk(target_dir):
            for filename in files:
                if should_skip_file(filename):
                    continue

                if Path(filename).suffix.lower() == extension:
                    full_path = os.path.join(root, filename)
                    size = os.path.getsize(full_path)
                    modified = get_last_modified(full_path)

                    results.append({
                        "name": filename,
                        "path": full_path,
                        "size": size,
                        "modified": modified
                    })

    except PermissionError:
        print(f"  Error: Permission denied for some files.")

    return results


def search_by_name(target_dir, keyword):
    """
    Searches for files containing the keyword in their name.
    Case-insensitive partial match.
    """
    keyword = keyword.lower()
    results = []

    try:
        for root, dirs, files in os.walk(target_dir):
            for filename in files:
                if should_skip_file(filename):
                    continue

                if keyword in filename.lower():
                    full_path = os.path.join(root, filename)
                    size = os.path.getsize(full_path)
                    modified = get_last_modified(full_path)

                    results.append({
                        "name": filename,
                        "path": full_path,
                        "size": size,
                        "modified": modified
                    })

    except PermissionError:
        print(f"  Error: Permission denied for some files.")

    return results


def display_search_results(results, query):
    """Displays search results in a formatted table."""
    if not results:
        print(f"\n  No files found matching '{query}'.")
        return

    print(f"\n  Found {len(results)} file(s) matching '{query}':\n")
    print(f"  {'#':<4} {'Filename':<30} {'Size':>10}  {'Modified':<18}")
    print("  " + "-" * 68)

    for i, file_info in enumerate(results, 1):
        name = file_info["name"]
        if len(name) > 28:
            name = name[:25] + "..."
        size = format_file_size(file_info["size"])
        modified = file_info["modified"]

        print(f"  {i:<4} {name:<30} {size:>10}  {modified:<18}")

    print("  " + "-" * 68)
    total_size = sum(f["size"] for f in results)
    print(f"  Total: {format_file_size(total_size)}")

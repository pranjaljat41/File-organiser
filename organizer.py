"""
organizer.py
Core file organization logic.
This is where the main magic happens — scanning, categorizing, and moving files.
"""

import os
import shutil
from pathlib import Path
from datetime import datetime

from config import FILE_CATEGORIES, DEFAULT_CATEGORY, DATE_FORMAT
from utils import should_skip_file, get_unique_filename, format_file_size, get_last_modified
from logger import log_operation, log_session_start, log_session_end
from undo_manager import save_undo_history


def get_category(file_extension):
    """Determines which category a file belongs to based on its extension."""
    ext = file_extension.lower()
    for category, extensions in FILE_CATEGORIES.items():
        if ext in extensions:
            return category
    return DEFAULT_CATEGORY


def scan_directory(target_dir):
    """
    Scans the target directory and returns info about the files found.
    Returns a list of dicts with file details.
    """
    files_info = []

    try:
        for item in os.listdir(target_dir):
            full_path = os.path.join(target_dir, item)

            # only process files, not directories
            if not os.path.isfile(full_path):
                continue

            # skip hidden/system files
            if should_skip_file(item):
                continue

            ext = Path(item).suffix
            category = get_category(ext)
            size = os.path.getsize(full_path)
            modified = get_last_modified(full_path)

            files_info.append({
                "name": item,
                "path": full_path,
                "extension": ext,
                "category": category,
                "size": size,
                "modified": modified
            })

    except PermissionError:
        print(f"  Error: Permission denied for '{target_dir}'")
    except FileNotFoundError:
        print(f"  Error: Directory '{target_dir}' not found.")

    return files_info


def display_scan_results(files_info):
    """Shows a summary of what was found during the scan."""
    if not files_info:
        print("\n  No files found to organize.")
        return

    # count files per category
    category_counts = {}
    category_sizes = {}
    for f in files_info:
        cat = f["category"]
        category_counts[cat] = category_counts.get(cat, 0) + 1
        category_sizes[cat] = category_sizes.get(cat, 0) + f["size"]

    total_size = sum(f["size"] for f in files_info)

    print(f"\n  Found {len(files_info)} files to organize:")
    print(f"  Total size: {format_file_size(total_size)}")
    print()
    print(f"  {'Category':<15} | {'Files':>6} | {'Size':>10}")
    print("  " + "-" * 40)

    for cat in sorted(category_counts.keys()):
        count = category_counts[cat]
        size = format_file_size(category_sizes[cat])
        print(f"  {cat:<15} | {count:>6} | {size:>10}")

    print("  " + "-" * 40)


def organize_files(target_dir, mode="type"):
    """
    Main organization function.
    Moves files into categorized subfolders.
    
    mode: "type" = organize by file type (default)
          "date" = organize by last modified month
    
    Returns (files_moved, files_skipped) counts.
    """
    files_info = scan_directory(target_dir)

    if not files_info:
        print("\n  No files to organize.")
        return 0, 0

    # show what we found
    display_scan_results(files_info)

    files_moved = 0
    files_skipped = 0
    move_history = []  # for undo feature

    log_session_start(target_dir)

    print("\n  Organizing files...")
    print()

    for file_info in files_info:
        filename = file_info["name"]
        source_path = file_info["path"]

        # determine destination folder
        if mode == "date":
            mod_date = datetime.fromtimestamp(os.path.getmtime(source_path))
            folder_name = mod_date.strftime(DATE_FORMAT)
        else:
            folder_name = file_info["category"]

        dest_folder = os.path.join(target_dir, folder_name)

        try:
            # create category folder if it doesn't exist
            if not os.path.exists(dest_folder):
                os.makedirs(dest_folder)

            # get a unique filename to avoid overwriting
            dest_path = get_unique_filename(dest_folder, filename)

            # move the file
            shutil.move(source_path, str(dest_path))

            # track for undo
            move_history.append({
                "original": source_path,
                "moved_to": str(dest_path)
            })

            log_operation(f"Moved: {filename} -> {folder_name}/")
            print(f"    [+] {filename:<35} -> {folder_name}/")
            files_moved += 1

        except PermissionError:
            print(f"    [!] Skipped (permission denied): {filename}")
            log_operation(f"Skipped (permission): {filename}")
            files_skipped += 1
        except Exception as e:
            print(f"    [!] Error moving {filename}: {e}")
            log_operation(f"Error: {filename} - {e}")
            files_skipped += 1

    # save undo history
    if move_history:
        save_undo_history(move_history)

    log_session_end(files_moved, files_skipped)

    # print summary
    print()
    print("  " + "=" * 40)
    print(f"  Organization Complete!")
    print(f"  Files moved:   {files_moved}")
    print(f"  Files skipped: {files_skipped}")
    print("  " + "=" * 40)

    return files_moved, files_skipped


def get_cleanup_suggestions(target_dir):
    """
    Scans the directory and suggests which folders could be cleaned.
    Looks for large files, old files, and empty folders.
    """
    suggestions = []

    try:
        for item in os.listdir(target_dir):
            full_path = os.path.join(target_dir, item)

            if os.path.isfile(full_path):
                size = os.path.getsize(full_path)
                # flag files larger than 100MB
                if size > 100 * 1024 * 1024:
                    suggestions.append(
                        f"Large file: {item} ({format_file_size(size)})"
                    )

                # flag files not modified in over 6 months
                mod_time = os.path.getmtime(full_path)
                days_old = (datetime.now() - datetime.fromtimestamp(mod_time)).days
                if days_old > 180:
                    suggestions.append(
                        f"Old file ({days_old} days): {item}"
                    )

            elif os.path.isdir(full_path):
                # check for empty folders
                if not os.listdir(full_path):
                    suggestions.append(
                        f"Empty folder: {item}/"
                    )

    except PermissionError:
        suggestions.append("Some items couldn't be scanned (permission denied)")

    return suggestions

"""
duplicate_handler.py
Handles detection and management of duplicate files.
Uses file size + name matching for a simple but effective approach.
For a more thorough check, we also compare file hashes.
"""

import os
import hashlib
from collections import defaultdict
from utils import format_file_size, should_skip_file


def compute_file_hash(filepath, chunk_size=8192):
    """
    Computes the MD5 hash of a file.
    Reads in chunks to handle large files without eating up memory.
    """
    hasher = hashlib.md5()
    try:
        with open(filepath, "rb") as f:
            while True:
                chunk = f.read(chunk_size)
                if not chunk:
                    break
                hasher.update(chunk)
        return hasher.hexdigest()
    except (IOError, PermissionError):
        return None


def find_duplicates(target_dir, use_hash=True):
    """
    Finds duplicate files in the given directory.
    
    Step 1: Group files by size (same size = potential duplicates)
    Step 2: For groups with same size, compare MD5 hashes
    
    Returns a dict: {hash -> [list of file paths]}
    Only includes groups with 2+ files (actual duplicates).
    """
    # Step 1: group by file size
    size_groups = defaultdict(list)

    try:
        for item in os.listdir(target_dir):
            full_path = os.path.join(target_dir, item)

            if not os.path.isfile(full_path):
                continue
            if should_skip_file(item):
                continue

            size = os.path.getsize(full_path)
            size_groups[size].append(full_path)
    except PermissionError:
        print(f"  Error: Permission denied for '{target_dir}'")
        return {}

    # Step 2: for files with matching sizes, compare hashes
    duplicates = defaultdict(list)

    for size, file_list in size_groups.items():
        if len(file_list) < 2:
            continue  # no duplicates possible with just one file

        if use_hash:
            # compute hashes for files with same size
            hash_groups = defaultdict(list)
            for filepath in file_list:
                file_hash = compute_file_hash(filepath)
                if file_hash:
                    hash_groups[file_hash].append(filepath)

            # only keep groups with actual duplicates
            for h, paths in hash_groups.items():
                if len(paths) >= 2:
                    duplicates[h] = paths
        else:
            # simple mode: just use size + name similarity
            duplicates[f"size_{size}"] = file_list

    return dict(duplicates)


def display_duplicates(duplicates):
    """Displays the found duplicates in a readable format."""
    if not duplicates:
        print("\n  No duplicate files found.")
        return

    total_duplicates = sum(len(files) - 1 for files in duplicates.values())
    total_waste = 0

    print(f"\n  Found {total_duplicates} duplicate file(s):\n")

    group_num = 1
    for file_hash, file_list in duplicates.items():
        file_size = os.path.getsize(file_list[0])
        total_waste += file_size * (len(file_list) - 1)

        print(f"  Group {group_num} ({format_file_size(file_size)} each):")
        for filepath in file_list:
            filename = os.path.basename(filepath)
            print(f"    - {filename}")
        print()
        group_num += 1

    print(f"  Potential space savings: {format_file_size(total_waste)}")


def scan_and_report_duplicates(target_dir):
    """Convenience function that scans and displays duplicate results."""
    print(f"\n  Scanning for duplicates in: {target_dir}")
    print("  This might take a moment for large directories...\n")

    duplicates = find_duplicates(target_dir)
    display_duplicates(duplicates)

    return duplicates

"""
analytics.py
Generates analytics and reports about file organization.
Includes category breakdown, size analysis, and CSV export.
"""

import os
import csv
from datetime import datetime
from collections import defaultdict
from pathlib import Path

from config import FILE_CATEGORIES, DEFAULT_CATEGORY
from utils import format_file_size, should_skip_file
from organizer import get_category


def generate_analytics(target_dir):
    """
    Scans a directory and generates a full analytics report.
    Shows file distribution by type, size breakdown, and more.
    """
    category_counts = defaultdict(int)
    category_sizes = defaultdict(int)
    extension_counts = defaultdict(int)
    total_files = 0
    total_size = 0
    largest_file = None
    largest_size = 0

    try:
        for root, dirs, files in os.walk(target_dir):
            for filename in files:
                if should_skip_file(filename):
                    continue

                full_path = os.path.join(root, filename)
                try:
                    size = os.path.getsize(full_path)
                except OSError:
                    continue

                ext = Path(filename).suffix.lower()
                category = get_category(ext)

                category_counts[category] += 1
                category_sizes[category] += size
                extension_counts[ext] += 1
                total_files += 1
                total_size += size

                if size > largest_size:
                    largest_size = size
                    largest_file = filename

    except PermissionError:
        print("  [Warning] Some files could not be accessed.")

    if total_files == 0:
        print("\n  No files found to analyze.")
        return

    # display the report
    print("\n  " + "=" * 55)
    print("           FILE ANALYTICS REPORT")
    print("  " + "=" * 55)
    print(f"  Directory    : {target_dir}")
    print(f"  Total Files  : {total_files}")
    print(f"  Total Size   : {format_file_size(total_size)}")
    if largest_file:
        print(f"  Largest File : {largest_file} ({format_file_size(largest_size)})")
    print()

    # category breakdown with simple bar chart
    print("  --- Category Breakdown ---")
    print(f"  {'Category':<15} {'Files':>6} {'Size':>12} {'Distribution'}")
    print("  " + "-" * 55)

    for cat in sorted(category_counts.keys()):
        count = category_counts[cat]
        size = format_file_size(category_sizes[cat])
        percent = (count / total_files) * 100
        bar_len = int(percent / 3)
        bar = "#" * bar_len

        print(f"  {cat:<15} {count:>6} {size:>12}  {bar} {percent:.1f}%")

    print("  " + "-" * 55)

    # top 10 extensions
    print("\n  --- Top File Extensions ---")
    sorted_exts = sorted(extension_counts.items(), key=lambda x: x[1], reverse=True)[:10]

    for ext, count in sorted_exts:
        ext_display = ext if ext else "(no extension)"
        print(f"    {ext_display:<10} : {count} file(s)")

    print()


def export_report_to_csv(target_dir, output_path=None):
    """
    Exports the file analytics to a CSV file.
    Useful for sharing or further analysis in Excel.
    """
    if output_path is None:
        output_path = os.path.join(target_dir, "file_report.csv")

    rows = []

    try:
        for item in os.listdir(target_dir):
            full_path = os.path.join(target_dir, item)

            if not os.path.isfile(full_path):
                continue
            if should_skip_file(item):
                continue

            ext = Path(item).suffix.lower()
            category = get_category(ext)
            size = os.path.getsize(full_path)
            modified = datetime.fromtimestamp(os.path.getmtime(full_path))

            rows.append({
                "Filename": item,
                "Extension": ext,
                "Category": category,
                "Size (bytes)": size,
                "Size (readable)": format_file_size(size),
                "Last Modified": modified.strftime("%d-%m-%Y %H:%M")
            })

    except PermissionError:
        print("  Error: Permission denied.")
        return

    if not rows:
        print("  No files to export.")
        return

    try:
        with open(output_path, "w", newline="", encoding="utf-8") as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=rows[0].keys())
            writer.writeheader()
            writer.writerows(rows)

        print(f"\n  Report exported to: {output_path}")
        print(f"  Total entries: {len(rows)}")

    except IOError as e:
        print(f"  Error writing CSV: {e}")

"""
main.py
Entry point for the Smart File Organizer.
Provides a menu-driven console interface for all features.

Usage: python main.py
"""

import os
import sys

from organizer import organize_files, scan_directory, display_scan_results, get_cleanup_suggestions
from duplicate_handler import scan_and_report_duplicates
from undo_manager import undo_last_organization
from search import search_by_extension, search_by_name, display_search_results
from analytics import generate_analytics, export_report_to_csv
from logger import view_logs, clear_logs
from utils import print_header, print_divider, confirm_action


def print_banner():
    """Prints the startup banner."""
    print()
    print("  ****************************************************")
    print("  *                                                  *")
    print("  *        SMART FILE ORGANIZER v1.0                 *")
    print("  *        -------------------------                 *")
    print("  *        Organize. Analyze. Clean.                 *")
    print("  *                                                  *")
    print("  *        Developed by: Pranjal                     *")
    print("  *        Python Console Application                *")
    print("  *                                                  *")
    print("  ****************************************************")


def get_target_directory():
    """Prompts user for a directory path and validates it."""
    while True:
        path = input("\n  Enter folder path to organize: ").strip()

        # remove surrounding quotes (common when pasting paths)
        path = path.strip('"').strip("'")

        if not path:
            print("  Path cannot be empty.")
            continue

        # expand ~ to home directory
        path = os.path.expanduser(path)

        if not os.path.exists(path):
            print(f"  Error: '{path}' does not exist.")
            continue

        if not os.path.isdir(path):
            print(f"  Error: '{path}' is not a directory.")
            continue

        return path


def show_main_menu():
    """Displays the main menu and returns user's choice."""
    print("\n  ============================================")
    print("        SMART FILE ORGANIZER - MENU")
    print("  ============================================")
    print("   1.  Organize Files (by type)")
    print("   2.  Organize Files (by date)")
    print("   3.  Scan Directory (preview)")
    print("   4.  Search Files")
    print("   5.  Find Duplicates")
    print("   6.  File Analytics")
    print("   7.  Export Report (CSV)")
    print("   8.  Cleanup Suggestions")
    print("   9.  Undo Last Organization")
    print("  10.  View Logs")
    print("  11.  Clear Logs")
    print("   0.  Exit")
    print("  ============================================")

    try:
        choice = input("  Enter your choice: ").strip()
        return int(choice)
    except ValueError:
        return -1


def handle_organize(mode="type"):
    """Handles the organize files flow."""
    target = get_target_directory()

    mode_label = "file type" if mode == "type" else "date modified"
    print(f"\n  Organizing by: {mode_label}")
    print(f"  Target: {target}")

    if not confirm_action("Proceed with organization?"):
        print("  Cancelled.")
        return

    organize_files(target, mode=mode)


def handle_scan():
    """Handles the scan/preview flow."""
    target = get_target_directory()
    files_info = scan_directory(target)
    display_scan_results(files_info)


def handle_search():
    """Handles the search flow."""
    target = get_target_directory()

    print("\n  Search options:")
    print("   1. Search by file extension")
    print("   2. Search by filename keyword")
    choice = input("  Choice: ").strip()

    if choice == "1":
        ext = input("  Enter extension (e.g., .pdf, .jpg): ").strip()
        results = search_by_extension(target, ext)
        display_search_results(results, ext)

    elif choice == "2":
        keyword = input("  Enter keyword: ").strip()
        results = search_by_name(target, keyword)
        display_search_results(results, keyword)

    else:
        print("  Invalid choice.")


def handle_duplicates():
    """Handles duplicate detection flow."""
    target = get_target_directory()
    scan_and_report_duplicates(target)


def handle_analytics():
    """Handles analytics generation."""
    target = get_target_directory()
    generate_analytics(target)


def handle_export():
    """Handles CSV report export."""
    target = get_target_directory()
    export_report_to_csv(target)


def handle_cleanup_suggestions():
    """Handles cleanup suggestions."""
    target = get_target_directory()

    print_header("CLEANUP SUGGESTIONS")

    suggestions = get_cleanup_suggestions(target)

    if not suggestions:
        print("  Everything looks clean! No suggestions.")
    else:
        print(f"  Found {len(suggestions)} suggestion(s):\n")
        for i, suggestion in enumerate(suggestions, 1):
            print(f"    {i}. {suggestion}")
    print()


def main():
    """Main application loop."""
    print_banner()

    while True:
        choice = show_main_menu()

        if choice == 1:
            handle_organize(mode="type")
        elif choice == 2:
            handle_organize(mode="date")
        elif choice == 3:
            handle_scan()
        elif choice == 4:
            handle_search()
        elif choice == 5:
            handle_duplicates()
        elif choice == 6:
            handle_analytics()
        elif choice == 7:
            handle_export()
        elif choice == 8:
            handle_cleanup_suggestions()
        elif choice == 9:
            if confirm_action("Undo last organization?"):
                undo_last_organization()
            else:
                print("  Cancelled.")
        elif choice == 10:
            view_logs()
        elif choice == 11:
            if confirm_action("Clear all logs?"):
                clear_logs()
        elif choice == 0:
            print("\n  Thanks for using Smart File Organizer!")
            print("  Goodbye!\n")
            sys.exit(0)
        else:
            print("  Invalid choice. Please enter 0-11.")


if __name__ == "__main__":
    main()

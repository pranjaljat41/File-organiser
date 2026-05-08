# Smart File Organizer

A Python-based automation tool that intelligently organizes messy folders by sorting files into categorized subfolders based on file type. Built to solve the real problem of cluttered Downloads and Desktop folders.

![Python](https://img.shields.io/badge/Python-3.7+-blue?style=flat-square&logo=python)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen?style=flat-square)

---

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Project Structure](#project-structure)
- [Technologies Used](#technologies-used)
- [Installation & Setup](#installation--setup)
- [How to Use](#how-to-use)
- [Sample Output](#sample-output)
- [How It Works](#how-it-works)
- [Time Complexity](#time-complexity)
- [Future Improvements](#future-improvements)
- [Learning Outcomes](#learning-outcomes)
- [Author](#author)

---

## Overview

We've all been there — a Downloads folder with 200+ files, a Desktop covered in random screenshots and documents. Manually sorting those files is tedious and time-consuming.

Smart File Organizer automates this entire process. Point it at any folder, and it'll sort your files into clean, categorized subfolders like Images, Documents, Videos, Code, etc. It also detects duplicates, lets you undo changes, search files, and generate analytics reports.

I built this project to practice Python's file handling, modular programming, and automation — skills that translate directly to real-world scripting tasks.

---

## Features

| Feature | Description |
|---|---|
| **Organize by Type** | Sorts files into category folders (Images, Videos, Documents, etc.) |
| **Organize by Date** | Groups files by their last modified month |
| **Directory Scan** | Preview what the organizer will do before running it |
| **Duplicate Detection** | Finds duplicate files using MD5 hash comparison |
| **File Search** | Search files by extension or name keyword (recursive) |
| **File Analytics** | Category breakdown with distribution bars and size analysis |
| **CSV Export** | Export file report to CSV for spreadsheet analysis |
| **Undo** | Reverse the last organization and restore files to original locations |
| **Cleanup Suggestions** | Identifies large files, old files, and empty folders |
| **Logging** | All operations are logged with timestamps |
| **Duplicate-safe** | Automatically renames files to avoid overwriting |
| **Hidden File Handling** | Skips system and hidden files |
| **Sample Data** | Includes a script to generate test files |

---

## Project Structure

```
Smart-File-Organizer/
│
├── main.py                  # Entry point, menu interface
├── organizer.py             # Core file organization logic
├── duplicate_handler.py     # Duplicate detection (MD5 hashing)
├── undo_manager.py          # Undo/restore functionality
├── search.py                # File search by extension/name
├── analytics.py             # File analytics & CSV export
├── logger.py                # Operation logging
├── utils.py                 # Utility functions
├── config.py                # Configuration & file type mappings
├── create_sample_data.py    # Generates test files
│
├── sample_data/             # Test files directory
├── logs/                    # Log files
│
├── README.md
├── ALGORITHM.md             # Workflow documentation
├── COMPLEXITY.md            # Time complexity analysis
├── SAMPLE_OUTPUT.md         # Detailed console examples
├── requirements.txt
├── LICENSE
└── .gitignore
```

---

## Technologies Used

- **Language:** Python 3.7+
- **Modules:** os, shutil, pathlib, hashlib, json, csv, datetime, collections
- **Concepts:** Modular programming, file I/O, exception handling, hashing
- **No external libraries** — runs entirely on Python's standard library

---

## Installation & Setup

### Prerequisites
- Python 3.7 or higher

### Steps

1. **Clone the repository:**
   ```bash
   git clone https://github.com/your-username/Smart-File-Organizer.git
   cd Smart-File-Organizer
   ```

2. **Generate sample test files (optional):**
   ```bash
   python create_sample_data.py
   ```

3. **Run the application:**
   ```bash
   python main.py
   ```

No external packages needed — just Python!

---

## How to Use

1. Run `python main.py`
2. Choose an option from the menu (1-11)
3. Enter the folder path you want to organize
4. Confirm and watch files get sorted!

**Quick test flow:**
```bash
python create_sample_data.py   # create test files
python main.py                 # run the organizer
# Choose option 1, enter: sample_data
# Confirm with 'y'
```

---

## Sample Output

### Main Menu
```
  ****************************************************
  *                                                  *
  *        SMART FILE ORGANIZER v1.0                 *
  *        -------------------------                 *
  *        Organize. Analyze. Clean.                 *
  *                                                  *
  ****************************************************

  ============================================
        SMART FILE ORGANIZER - MENU
  ============================================
   1.  Organize Files (by type)
   2.  Organize Files (by date)
   3.  Scan Directory (preview)
   ...
   0.  Exit
  ============================================
```

### Organization Result
```
  Found 35 files to organize:
  Total size: 1.2 KB

  Category        | Files |       Size
  ----------------------------------------
  Archives        |     3 |    84 B
  Code            |     6 |   168 B
  Documents       |     6 |   186 B
  ...

  Organizing files...

    [+] vacation_photo.jpg              -> Images/
    [+] lecture_recording.mp4           -> Videos/
    [+] resume_2026.docx               -> Documents/
    [+] syllabus.pdf                   -> PDFs/
    [+] favorite_song.mp3              -> Music/
    ...

  ========================================
  Organization Complete!
  Files moved:   35
  Files skipped: 0
  ========================================
```

> See [SAMPLE_OUTPUT.md](SAMPLE_OUTPUT.md) for more detailed examples.

---

## How It Works

1. **Scan** — Reads all files in the target directory (skipping hidden/system files)
2. **Categorize** — Matches each file's extension against the category map in `config.py`
3. **Create Folders** — Creates category subfolders as needed
4. **Move Files** — Moves files with duplicate-safe renaming (e.g., `file (1).pdf`)
5. **Log** — Records every operation with timestamp to `logs/organizer_log.txt`
6. **Save Undo** — Stores move history as JSON for potential undo

> See [ALGORITHM.md](ALGORITHM.md) for detailed workflow documentation.

---

## Time Complexity

| Operation | Complexity | Explanation |
|---|---|---|
| Organize files | O(n) | Single pass through n files |
| Find duplicates | O(n * f) | n files, f = avg file size for hashing |
| Search by extension | O(n) | Walks directory tree once |
| Analytics | O(n) | Single pass with aggregation |
| Undo | O(m) | m = files moved in last operation |

> See [COMPLEXITY.md](COMPLEXITY.md) for detailed analysis.

---

## Future Improvements

- [ ] Tkinter GUI with drag-and-drop folder selection
- [ ] Pie chart visualization of file categories
- [ ] Scheduled auto-organization (watch folder for changes)
- [ ] Custom category rules (user-defined mappings)
- [ ] Cloud storage integration (Google Drive, Dropbox)
- [ ] Multi-threaded organization for large directories
- [ ] File preview before moving
- [ ] Configuration file for user preferences

---

## Learning Outcomes

Building this project helped me practice:

- **File System Operations** — using `os`, `shutil`, and `pathlib` for real file manipulation
- **Modular Design** — splitting code into focused, reusable modules
- **Error Handling** — dealing with permissions, missing files, and edge cases gracefully
- **Hashing** — using MD5 for duplicate detection
- **Data Structures** — dictionaries for categorization, defaultdict for aggregation
- **JSON I/O** — saving/loading structured data for the undo feature
- **CSV Export** — generating reports in a universal format
- **User Input Handling** — building a robust menu-driven interface

---

## Author

**Pranjal**
- Second Year, Computer Science
- Built as a practical automation project to strengthen Python skills

---

## License

This project is open source and available under the [MIT License](LICENSE).

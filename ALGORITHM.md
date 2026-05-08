# Algorithm & Workflow Documentation

Step-by-step logic for each major feature in Smart File Organizer.

---

## 1. File Organization Workflow

```
START
  |
  v
Get target directory from user
  |
  v
Validate directory exists and is accessible
  |
  v
Scan directory: list all files (skip dirs, hidden files, system files)
  |
  v
For each file:
  |-- Get file extension
  |-- Look up extension in FILE_CATEGORIES dict
  |-- If found -> assign that category
  |-- If not found -> assign "Others"
  |
  v
Display scan summary (category counts, total size)
  |
  v
Ask user for confirmation
  |
  v
For each file:
  |-- Determine destination folder name
  |-- Create folder if it doesn't exist (os.makedirs)
  |-- Check if filename already exists in destination
  |     |-- If yes -> append counter: file (1).ext, file (2).ext, ...
  |     |-- If no -> use original name
  |-- Move file using shutil.move()
  |-- Log the operation
  |-- Add to undo history
  |
  v
Save undo history to JSON file
Log session end with summary
Print results
  |
  v
END
```

---

## 2. Duplicate Detection Algorithm

```
Step 1: Group files by size
  - Files with unique sizes CANNOT be duplicates
  - This eliminates most files without expensive hashing

Step 2: For same-size groups, compute MD5 hash
  - Read file in 8KB chunks (memory efficient)
  - Compare hashes

Step 3: Collect groups where 2+ files share the same hash
  - These are confirmed duplicates (same content)

Step 4: Display results with potential space savings
```

**Why this two-step approach?**
- Hashing every file is slow for large directories
- Size comparison is O(1) per file and eliminates ~90% of candidates
- We only hash the remaining potential duplicates

---

## 3. Undo System

```
During organization:
  - For each file moved, record: {original_path, moved_to_path}
  - Save this list as JSON to logs/undo_history.json

During undo:
  1. Load the JSON history
  2. For each entry:
     - Check if moved_to_path still exists
     - Move file back to original_path using shutil.move()
  3. Clean up empty folders created during organization
  4. Delete the undo history file (single-use)
```

---

## 4. File Search Algorithm

### By Extension
```
1. Normalize the extension (add dot if missing, lowercase)
2. Walk the directory tree recursively (os.walk)
3. For each file:
   - Extract extension using pathlib
   - Compare with target extension
   - If match -> add to results with metadata
4. Display formatted results
```

### By Name Keyword
```
1. Convert keyword to lowercase
2. Walk directory tree recursively
3. For each file:
   - Convert filename to lowercase
   - Check if keyword is a substring (partial match)
   - If match -> add to results
4. Display results
```

---

## 5. Analytics Generation

```
1. Walk the entire directory tree (recursive)
2. For each file:
   - Get extension, size, category
   - Increment category counters
   - Track largest file
   - Count extensions
3. Calculate percentages
4. Generate bar chart (# characters scaled to percentage)
5. Display top 10 extensions
6. Print formatted report
```

---

## 6. Category Lookup

```
FILE_CATEGORIES = {
    "Images": [".jpg", ".png", ...],
    "Videos": [".mp4", ".avi", ...],
    ...
}

get_category(extension):
    for each category in FILE_CATEGORIES:
        if extension in category's extension list:
            return category name
    return "Others"
```

**Design choice:** Using a dictionary of lists. Could use a reverse map (extension -> category) for O(1) lookup, but the current approach is clearer and the number of categories is small (constant factor).

---

## 7. Unique Filename Generation

```
get_unique_filename(folder, filename):
    full_path = folder / filename
    
    if full_path doesn't exist:
        return full_path  (no conflict)
    
    split filename into (name, extension)
    counter = 1
    
    while full_path exists:
        new_name = "name (counter).extension"
        full_path = folder / new_name
        counter += 1
    
    return full_path
```

Example: `report.pdf` -> `report (1).pdf` -> `report (2).pdf`

---

## 8. Cleanup Suggestions

```
For each item in directory:
    If file:
        - Check size > 100MB -> suggest as "large file"
        - Check modified date > 180 days ago -> suggest as "old file"
    If directory:
        - Check if empty -> suggest removal
    
Return list of suggestions
```

---

## Design Decisions

1. **Why separate config.py?** — Makes it trivial to add new file types or change categories without touching logic code.

2. **Why JSON for undo history?** — Human-readable, easy to debug, and Python has built-in JSON support.

3. **Why MD5 for duplicates?** — Fast enough for file comparison, and collision risk is negligible for this use case. SHA-256 would be overkill.

4. **Why not use watchdog for real-time monitoring?** — Keeping the project dependency-free. Watchdog would be a great future enhancement though.

5. **Why modular files instead of one big script?** — Each module has a clear responsibility. You can reuse `duplicate_handler.py` in a different project without dragging along the organizer logic.

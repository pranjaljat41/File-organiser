# Time Complexity Analysis

Detailed breakdown of time and space complexity for each operation in Smart File Organizer.

Let **n** = number of files in the target directory, **f** = average file size, **d** = directory depth.

---

## 1. Organize Files

| Metric | Complexity |
|---|---|
| Time | **O(n)** |
| Space | **O(n)** |

**Breakdown:**
- Scanning directory: O(n) — `os.listdir()` iterates all entries
- Categorizing each file: O(n * c) where c = number of categories — but c is constant (10), so effectively O(n)
- Creating folders: O(k) where k = unique categories found — k <= c, constant
- Moving files: O(n) — `shutil.move()` is O(1) for same-filesystem moves (just renames the inode)
- Saving undo history: O(n) — JSON serialization of n entries

**Total: O(n)**

---

## 2. Duplicate Detection

| Metric | Complexity |
|---|---|
| Time | **O(n * f)** |
| Space | **O(n)** |

**Breakdown:**
- Step 1 - Size grouping: O(n) — single pass with dictionary
- Step 2 - Hash computation: O(m * f) where m = files with duplicate sizes
  - Reading file in chunks: O(f / chunk_size) per file
  - MD5 update per chunk: O(chunk_size)
- In worst case (all files same size): m = n, so O(n * f)
- In practice: m << n (most files have unique sizes), so much faster

---

## 3. File Search

### By Extension
| Metric | Complexity |
|---|---|
| Time | **O(n * d)** |
| Space | **O(r)** where r = results |

`os.walk()` traverses the entire directory tree. For each file, extension comparison is O(1).

### By Keyword
| Metric | Complexity |
|---|---|
| Time | **O(n * d * k)** |
| Space | **O(r)** |

Where k = average filename length. `str.contains()` is O(k) per file.

---

## 4. Analytics

| Metric | Complexity |
|---|---|
| Time | **O(n * d)** |
| Space | **O(c + e)** |

Where c = categories, e = unique extensions. Both are bounded constants in practice.

- Walking directory: O(n * d) with `os.walk()`
- Category lookup per file: O(c) — constant
- Aggregation: O(1) per file (dictionary operations)
- Report generation: O(c + e) — constant

---

## 5. Undo Operation

| Metric | Complexity |
|---|---|
| Time | **O(m)** |
| Space | **O(m)** |

Where m = files moved in the last organization session.

- Loading JSON history: O(m)
- Moving each file back: O(1) per file (same filesystem)
- Cleaning empty folders: O(m) in worst case

---

## 6. Unique Filename Generation

| Metric | Complexity |
|---|---|
| Time | **O(k)** |
| Space | **O(1)** |

Where k = number of existing files with the same base name. Typically k is very small (0-3), so effectively O(1).

---

## 7. Scan Directory

| Metric | Complexity |
|---|---|
| Time | **O(n)** |
| Space | **O(n)** |

Single pass through `os.listdir()`, collecting file metadata. Each `os.path.getsize()` and `os.path.getmtime()` call is O(1).

---

## 8. CSV Export

| Metric | Complexity |
|---|---|
| Time | **O(n)** |
| Space | **O(n)** |

Collects all file data in a list, then writes to CSV. Both operations are linear.

---

## 9. Cleanup Suggestions

| Metric | Complexity |
|---|---|
| Time | **O(n)** |
| Space | **O(s)** where s = number of suggestions |

Single pass through directory entries, checking size and modification date (both O(1) per file).

---

## Summary Table

| Operation | Time | Space |
|---|---|---|
| Organize files | O(n) | O(n) |
| Find duplicates | O(n * f) | O(n) |
| Search (extension) | O(n * d) | O(r) |
| Search (keyword) | O(n * d * k) | O(r) |
| Analytics | O(n * d) | O(c + e) |
| Undo | O(m) | O(m) |
| Unique filename | O(k) ~= O(1) | O(1) |
| Scan directory | O(n) | O(n) |
| CSV export | O(n) | O(n) |
| Cleanup suggestions | O(n) | O(s) |

---

## Practical Performance

For typical personal folders:
- **< 100 files**: Instant (< 0.1 seconds)
- **100-1000 files**: Fast (< 1 second)
- **1000-10000 files**: A few seconds
- **10000+ files**: May take 5-30 seconds depending on disk speed

The main bottleneck is disk I/O (reading file metadata and moving files), not computation.

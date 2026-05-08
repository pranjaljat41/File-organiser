# Sample Console Output

Realistic examples of interacting with the Smart File Organizer.

---

## 1. Application Startup

```
  ****************************************************
  *                                                  *
  *        SMART FILE ORGANIZER v1.0                 *
  *        -------------------------                 *
  *        Organize. Analyze. Clean.                 *
  *                                                  *
  *        Developed by: Pranjal                     *
  *        Python Console Application                *
  *                                                  *
  ****************************************************

  ============================================
        SMART FILE ORGANIZER - MENU
  ============================================
   1.  Organize Files (by type)
   2.  Organize Files (by date)
   3.  Scan Directory (preview)
   4.  Search Files
   5.  Find Duplicates
   6.  File Analytics
   7.  Export Report (CSV)
   8.  Cleanup Suggestions
   9.  Undo Last Organization
  10.  View Logs
  11.  Clear Logs
   0.  Exit
  ============================================
  Enter your choice:
```

---

## 2. Generating Sample Data

```
> python create_sample_data.py

  Created 35 sample files in sample_data/
  Total files: 35

  Now run: python main.py
  And organize the sample_data/ folder to test!
```

---

## 3. Scanning a Directory (Preview)

```
  Enter your choice: 3

  Enter folder path to organize: sample_data

  Found 35 files to organize:
  Total size: 1.2 KB

  Category        |  Files |       Size
  ----------------------------------------
  Archives        |      3 |     84 B
  Code            |      6 |    168 B
  Documents       |      6 |    186 B
  Executables     |      1 |     32 B
  Images          |      5 |    145 B
  Music           |      3 |     87 B
  Others          |      3 |     81 B
  PDFs            |      3 |     93 B
  Videos          |      3 |     90 B
  ----------------------------------------
```

---

## 4. Organizing Files by Type

```
  Enter your choice: 1

  Enter folder path to organize: sample_data

  Organizing by: file type
  Target: C:\Users\Pranjal\Desktop\sample_data
  Proceed with organization? (y/n): y

  Found 35 files to organize:
  Total size: 1.2 KB
  ...

  Organizing files...

    [+] vacation_photo.jpg              -> Images/
    [+] profile_picture.png             -> Images/
    [+] screenshot_2026.png             -> Images/
    [+] logo_design.svg                 -> Images/
    [+] wallpaper.bmp                   -> Images/
    [+] lecture_recording.mp4           -> Videos/
    [+] birthday_clip.avi               -> Videos/
    [+] tutorial_video.mkv              -> Videos/
    [+] resume_2026.docx                -> Documents/
    [+] class_notes.txt                 -> Documents/
    [+] project_report.docx             -> Documents/
    [+] budget_sheet.xlsx               -> Documents/
    [+] presentation.pptx               -> Documents/
    [+] contacts.csv                    -> Documents/
    [+] syllabus.pdf                    -> PDFs/
    [+] assignment_solutions.pdf        -> PDFs/
    [+] ebook_chapter1.pdf              -> PDFs/
    [+] favorite_song.mp3               -> Music/
    [+] podcast_episode.mp3             -> Music/
    [+] ringtone.wav                    -> Music/
    [+] project_backup.zip              -> Archives/
    [+] old_photos.rar                  -> Archives/
    [+] source_code.tar.gz              -> Archives/
    [+] hello_world.py                  -> Code/
    [+] index.html                      -> Code/
    [+] styles.css                      -> Code/
    [+] app.js                          -> Code/
    [+] Main.java                       -> Code/
    [+] database_queries.sql            -> Code/
    [+] installer_setup.exe             -> Executables/
    [+] random_file.dat                 -> Others/
    [+] config.ini                      -> Others/
    [+] notes.log                       -> Others/

  ========================================
  Organization Complete!
  Files moved:   33
  Files skipped: 0
  ========================================
```

---

## 5. File Analytics

```
  Enter your choice: 6

  Enter folder path to organize: sample_data

  =======================================================
           FILE ANALYTICS REPORT
  =======================================================
  Directory    : sample_data
  Total Files  : 33
  Total Size   : 1.1 KB
  Largest File : resume_2026.docx (36 B)

  --- Category Breakdown ---
  Category         Files         Size Distribution
  -------------------------------------------------------
  Archives             3       84 B  ###  9.1%
  Code                 6      168 B  ######  18.2%
  Documents            6      186 B  ######  18.2%
  Executables          1       32 B  #  3.0%
  Images               5      145 B  #####  15.2%
  Music                3       87 B  ###  9.1%
  Others               3       81 B  ###  9.1%
  PDFs                 3       93 B  ###  9.1%
  Videos               3       90 B  ###  9.1%
  -------------------------------------------------------

  --- Top File Extensions ---
    .docx      : 2 file(s)
    .mp3       : 2 file(s)
    .png       : 2 file(s)
    .pdf       : 3 file(s)
    .py        : 1 file(s)
    ...
```

---

## 6. Search by Extension

```
  Enter your choice: 4

  Enter folder path to organize: sample_data

  Search options:
   1. Search by file extension
   2. Search by filename keyword
  Choice: 1
  Enter extension (e.g., .pdf, .jpg): .pdf

  Found 3 file(s) matching '.pdf':

  #    Filename                           Size  Modified
  --------------------------------------------------------------------
  1    syllabus.pdf                        28 B  08-05-2026 23:18
  2    assignment_solutions.pdf            36 B  08-05-2026 23:18
  3    ebook_chapter1.pdf                  29 B  08-05-2026 23:18
  --------------------------------------------------------------------
  Total: 93 B
```

---

## 7. Duplicate Detection

```
  Enter your choice: 5

  Enter folder path to organize: C:\Users\Pranjal\Downloads

  Scanning for duplicates in: C:\Users\Pranjal\Downloads
  This might take a moment for large directories...

  Found 2 duplicate file(s):

  Group 1 (256.0 KB each):
    - screenshot_2026.png
    - screenshot_2026 (1).png

  Group 2 (1.2 MB each):
    - lecture_notes.pdf
    - lecture_notes_copy.pdf

  Potential space savings: 1.4 MB
```

---

## 8. Undo Organization

```
  Enter your choice: 9
  Undo last organization? (y/n): y

  Found 33 file(s) to restore...

    [<-] Restored: vacation_photo.jpg
    [<-] Restored: profile_picture.png
    [<-] Restored: lecture_recording.mp4
    ...
    [x] Removed empty folder: Images/
    [x] Removed empty folder: Videos/
    [x] Removed empty folder: Documents/
    [x] Removed empty folder: PDFs/
    [x] Removed empty folder: Music/
    [x] Removed empty folder: Archives/
    [x] Removed empty folder: Code/
    [x] Removed empty folder: Executables/
    [x] Removed empty folder: Others/

  Undo Complete: 33 restored, 0 failed.
```

---

## 9. Cleanup Suggestions

```
  Enter your choice: 8

  Enter folder path to organize: C:\Users\Pranjal\Downloads

  =======================================================
    CLEANUP SUGGESTIONS
  =======================================================
  Found 4 suggestion(s):

    1. Large file: game_installer.exe (2.3 GB)
    2. Large file: movie_backup.mkv (1.8 GB)
    3. Old file (245 days): old_assignment.pdf
    4. Empty folder: temp_folder/
```

---

## 10. CSV Export

```
  Enter your choice: 7

  Enter folder path to organize: sample_data

  Report exported to: sample_data/file_report.csv
  Total entries: 33
```

---

## 11. View Logs

```
  Enter your choice: 10

  === Organization Log ===
  ============================================================
    Organization Session Started
    Time: 08-05-2026 23:20:15
    Target: C:\Users\Pranjal\Desktop\sample_data
  ============================================================
  [08-05-2026 23:20:15] Moved: vacation_photo.jpg -> Images/
  [08-05-2026 23:20:15] Moved: lecture_recording.mp4 -> Videos/
  [08-05-2026 23:20:15] Moved: resume_2026.docx -> Documents/
  ...
    Session Complete at 08-05-2026 23:20:16
    Files moved: 33
    Files skipped: 0
  ------------------------------------------------------------
```

---

## 12. Exit

```
  Enter your choice: 0

  Thanks for using Smart File Organizer!
  Goodbye!
```

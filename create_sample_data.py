"""
create_sample_data.py
Creates sample test files in the sample_data/ directory for testing the organizer.
Run this once to populate sample_data/ with dummy files of various types.
"""

import os

SAMPLE_FILES = [
    # Images
    "vacation_photo.jpg",
    "profile_picture.png",
    "screenshot_2026.png",
    "logo_design.svg",
    "wallpaper.bmp",

    # Videos
    "lecture_recording.mp4",
    "birthday_clip.avi",
    "tutorial_video.mkv",

    # Documents
    "resume_2026.docx",
    "class_notes.txt",
    "project_report.docx",
    "budget_sheet.xlsx",
    "presentation.pptx",
    "contacts.csv",

    # PDFs
    "syllabus.pdf",
    "assignment_solutions.pdf",
    "ebook_chapter1.pdf",

    # Music
    "favorite_song.mp3",
    "podcast_episode.mp3",
    "ringtone.wav",

    # Archives
    "project_backup.zip",
    "old_photos.rar",
    "source_code.tar.gz",

    # Code
    "hello_world.py",
    "index.html",
    "styles.css",
    "app.js",
    "Main.java",
    "database_queries.sql",

    # Executables
    "installer_setup.exe",

    # Others
    "random_file.dat",
    "config.ini",
    "notes.log",
]


def create_samples():
    """Creates empty sample files for testing."""
    sample_dir = os.path.join(os.path.dirname(__file__), "sample_data")

    if not os.path.exists(sample_dir):
        os.makedirs(sample_dir)

    created = 0
    for filename in SAMPLE_FILES:
        filepath = os.path.join(sample_dir, filename)
        if not os.path.exists(filepath):
            with open(filepath, "w") as f:
                f.write(f"Sample file: {filename}\n")
            created += 1

    print(f"  Created {created} sample files in sample_data/")
    print(f"  Total files: {len(SAMPLE_FILES)}")
    print(f"\n  Now run: python main.py")
    print(f"  And organize the sample_data/ folder to test!")


if __name__ == "__main__":
    create_samples()

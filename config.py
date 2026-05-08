"""
config.py
Configuration file containing file type mappings and settings.
Keeps all the category definitions in one place so they're easy to update.
"""

# Maps folder names to their associated file extensions
FILE_CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".ico", ".webp", ".tiff", ".raw"],
    "Videos": [".mp4", ".avi", ".mkv", ".mov", ".wmv", ".flv", ".webm", ".m4v", ".3gp"],
    "Documents": [".doc", ".docx", ".txt", ".rtf", ".odt", ".ppt", ".pptx", ".xls", ".xlsx", ".csv"],
    "PDFs": [".pdf"],
    "Music": [".mp3", ".wav", ".flac", ".aac", ".ogg", ".wma", ".m4a"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz", ".bz2", ".xz"],
    "Code": [".py", ".java", ".cpp", ".c", ".js", ".html", ".css", ".php", ".rb", ".go",
             ".ts", ".swift", ".kt", ".rs", ".sh", ".bat", ".sql", ".json", ".xml", ".yaml", ".yml"],
    "Executables": [".exe", ".msi", ".dmg", ".app", ".deb", ".rpm"],
    "Fonts": [".ttf", ".otf", ".woff", ".woff2"],
    "Design": [".psd", ".ai", ".sketch", ".fig", ".xd"],
}

# Default folder for files that don't match any category
DEFAULT_CATEGORY = "Others"

# Files and folders to skip during organization
SKIP_FILES = {".ds_store", "thumbs.db", "desktop.ini", ".gitkeep"}
SKIP_PREFIXES = (".", "~")  # hidden files and temp files

# Log settings
LOG_DIR = "logs"
LOG_FILE = "organizer_log.txt"
UNDO_FILE = "undo_history.json"

# Date-based organization format
DATE_FORMAT = "%B %Y"  # e.g., "May 2026"

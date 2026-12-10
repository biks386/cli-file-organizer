import shutil
from pathlib import Path

CATEGORIES = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg"},
    "Documents": {".pdf", ".docx", ".txt", ".xlsx", ".pptx", ".md"},
    "Code": {".py", ".js", ".ts", ".java", ".cpp", ".c", ".html", ".css"},
    "Archives": {".zip", ".tar", ".gz", ".rar", ".7z"},
    "Media": {".mp4", ".mkv", ".mp3", ".wav"},
}

def get_category(extension: str) -> str:
    ext = extension.lower()
    for category, extensions in CATEGORIES.items():
        if ext in extensions:
            return category
    return "Others"

def organize_directory(directory: Path, dry_run: bool = True) -> None:
    """Sort top-level files in directory into category subfolders."""
    for item in directory.iterdir():
        if not item.is_file():
            continue

        category = get_category(item.suffix)
        target_dir = directory / category
        target_path = target_dir / item.name

        # Handle filename collision by appending a counter
        counter = 1
        while target_path.exists():
            target_path = target_dir / f"{item.stem}_{counter}{item.suffix}"
            counter += 1

        if dry_run:
            print(f"[DRY-RUN] Would move: {item.name} -> {category}/{target_path.name}")
        else:
            target_dir.mkdir(exist_ok=True)
            shutil.move(str(item), str(target_path))
            print(f"[MOVED] {item.name} -> {category}/{target_path.name}")
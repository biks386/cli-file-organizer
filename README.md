# CLI File Organizer & Duplicate Hunter

A zero-dependency Python CLI tool that hunts down exact duplicate files using size pre-filtering + SHA-256 hashing and organizes messy directories by file type.

## Features
* **Fast Duplicate Detection:** Two-pass engine groups files by byte size before hashing in 64 KB chunks—avoiding unnecessary disk I/O and RAM spikes.
* **Safe by Default:** Runs in `--dry-run` mode unless `--execute` is explicitly passed.
* **Collision-Safe Sorting:** Automatically renames incoming duplicates (`notes_1.txt`) instead of overwriting existing files.
* **Zero External Dependencies:** Built purely with Python's standard library (`pathlib`, `hashlib`, `shutil`, `argparse`).

## Usage

```bash
# Preview duplicates and organization plan (Dry Run - safe)
python main.py /path/to/folder --dupes --organize

# Organize files into category subfolders
python main.py /path/to/folder --organize --execute

# Find and permanently delete duplicate copies (keeps the first copy)
python main.py /path/to/folder --delete-dupes --execute
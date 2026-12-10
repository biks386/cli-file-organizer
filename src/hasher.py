import hashlib
from pathlib import Path
from collections import defaultdict

CHUNK_SIZE = 65536  # 64 KB

def get_file_hash(file_path: Path) -> str:
    """Compute SHA-256 hash of a file without loading it all into RAM."""
    hasher = hashlib.sha256()
    with file_path.open("rb") as f:
        while chunk := f.read(CHUNK_SIZE):
            hasher.update(chunk)
    return hasher.hexdigest()

def find_duplicates(directory: Path) -> dict[str, list[Path]]:
    """Return a dict of {hash: [list of duplicate file paths]}."""
    hashes = defaultdict(list)
    for item in directory.rglob("*"):
        if item.is_file():
            try:
                file_hash = get_file_hash(item)
                hashes[file_hash].append(item)
            except (PermissionError, OSError) as e:
                print(f"[SKIP] Could not read {item}: {e}")

    # Keep only hashes with more than 1 file
    return {h: paths for h, paths in hashes.items() if len(paths) > 1}
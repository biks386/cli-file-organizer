import argparse
from pathlib import Path
from src.hasher import find_duplicates
from src.sorter import organize_directory

def main():
    parser = argparse.ArgumentParser(description="CLI File Organizer & Duplicate Hunter")
    parser.add_argument("path", type=str, help="Target directory path")
    parser.add_argument("--organize", action="store_true", help="Sort files by extension")
    parser.add_argument("--dupes", action="store_true", help="Find duplicate files")
    parser.add_argument("--delete-dupes", action="store_true", help="Delete duplicate copies (keeps 1st)")
    parser.add_argument("--execute", action="store_true", help="Apply changes (default is dry-run)")

    args = parser.parse_args()
    target = Path(args.path).resolve()

    if not target.exists() or not target.is_dir():
        print(f"Error: '{target}' is not a valid directory.")
        return

    dry_run = not args.execute

    if args.dupes or args.delete_dupes:
        dupes = find_duplicates(target)
        if not dupes:
            print("No duplicates found.")
        for file_hash, paths in dupes.items():
            print(f"\nDuplicate Group ({file_hash[:8]}):")
            print(f"  [KEEP] {paths[0]}")
            for dup in paths[1:]:
                if args.delete_dupes and not dry_run:
                    dup.unlink()
                    print(f"  [DELETED] {dup}")
                else:
                    print(f"  [DUPLICATE] {dup}")

    if args.organize:
        organize_directory(target, dry_run=dry_run)

if __name__ == "__main__":
    main()E:\biks386>cd labs\labs\cli-flie-organizer
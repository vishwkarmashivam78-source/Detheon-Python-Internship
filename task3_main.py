"""Console interface for the Automated File Organizer."""

from pathlib import Path
from task3_organizer import organize_folder, remove_empty_subfolders


def main():
    print("===== AUTOMATED FILE ORGANIZER =====")
    folder_text = input("Enter the folder path to organize: ").strip().strip('"')
    folder = Path(folder_text).expanduser()

    try:
        planned = organize_folder(folder, dry_run=True)
    except ValueError as error:
        print(f"Error: {error}")
        return

    if not planned:
        print("No files found directly inside that folder.")
        return

    print("\nPreview — no files have been moved yet:")
    for original, destination in planned:
        print(f"{original.name}  ->  {destination.parent.name}/{destination.name}")

    answer = input("\nMove these files? Type YES to confirm: ").strip()
    if answer != "YES":
        print("Cancelled. No files were moved.")
        return

    try:
        completed = organize_folder(folder, dry_run=False)
        print(f"\nSuccessfully organized {len(completed)} file(s).")
    except OSError as error:
        print(f"An operating-system error occurred: {error}")
        return

    cleanup = input("Also remove empty subfolders? (y/N): ").strip().lower()
    if cleanup == "y":
        removed = remove_empty_subfolders(folder)
        print(f"Removed {len(removed)} empty folder(s).")
    print("Finished. No files were permanently deleted.")


if __name__ == "__main__":
    main()

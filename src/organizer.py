from pathlib import Path
import argparse
import shutil 

FILE_CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".odt", ".rtf"],
    "Spreadsheets": [".xls", ".xlsx", ".csv"],
    "Presentations": [".ppt", ".pptx"],
    "Videos": [".mp4", ".mov", ".avi", ".mkv"],
    "Music": [".mp3", ".wav", ".aac", ".flac"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Code": [".py", ".js", ".ts", ".html", ".css", ".java", ".cpp", ".c", ".sql"],
}


def get_category(file_path: Path) -> str:
    file_extension = file_path.suffix.lower()

    for category, extensions in FILE_CATEGORIES.items():
        if file_extension in extensions:
            return category

    return "Others"


def scan_folder(folder_path: Path):
    print(f"Scanning folder: {folder_path}")
    print("-" * 40)

    for item in folder_path.iterdir():
        if item.is_file():
            category = get_category(item)
            print(f"File: {item.name} -> Category: {category}")

def create_unique_path(destination: Path) -> Path:
    if not destination.exists():
        return destination

    counter = 1
    file_stem = destination.stem
    file_suffix = destination.suffix
    parent_folder = destination.parent

    while True:
        new_name = f"{file_stem}_{counter}{file_suffix}"
        new_path = parent_folder / new_name

        if not new_path.exists():
            return new_path

        counter += 1
                   
def organize_folder(folder_path: Path, dry_run: bool = False):
    print(f"Organizing folder: {folder_path}")
    print("-" * 40)

    for item in folder_path.iterdir():
        if item.is_file():
            category = get_category(item)
            category_folder = folder_path / category
            destination = category_folder / item.name

            category_folder.mkdir(exist_ok=True)

            final_destination = create_unique_path(destination)
            if dry_run:
                print(f"[DRY RUN] {item.name} -> {category}/{final_destination.name}")
                continue
            
            shutil.move(str(item), str(final_destination))
            
            print(f"Moved: {item.name} -> {category}/{final_destination.name}/")

def main():
    parser = argparse.ArgumentParser(
        description="A Python tool that organizes files by type."
    )

    parser.add_argument(
        "folder",
        help="Path to the folder you want to scan."
    )
    parser.add_argument(
    "--dry-run",
    action="store_true",
    help="Preview the changes without moving any files."
)

    args = parser.parse_args()

    folder_path = Path(args.folder).expanduser()

    if not folder_path.exists():
        print("Error: This folder does not exist.")
        return

    if not folder_path.is_dir():
        print("Error: This path is not a folder.")
        return

    print("Smart File Organizer")
    organize_folder(folder_path, args.dry_run)


if __name__ == "__main__":
    main()
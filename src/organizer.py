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
def organize_folder(folder_path: Path):
    print(f"Organizing folder: {folder_path}")
    print("-" * 40)

    for item in folder_path.iterdir():
        if item.is_file():
            category = get_category(item)
            category_folder = folder_path / category
            destination = category_folder / item.name

            category_folder.mkdir(exist_ok=True)

            shutil.move(str(item), str(destination))

            print(f"Moved: {item.name} -> {category}/")

def main():
    parser = argparse.ArgumentParser(
        description="A Python tool that organizes files by type."
    )

    parser.add_argument(
        "folder",
        help="Path to the folder you want to scan."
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
    organize_folder(folder_path)


if __name__ == "__main__":
    main()
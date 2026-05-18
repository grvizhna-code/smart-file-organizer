from pathlib import Path
import argparse
import shutil 
import logging 
import json 
import csv
from datetime import datetime
from typing import Optional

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

def setup_logging() -> None:
    logging.basicConfig(
        filename="organizer.log",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )
    
def load_categories(config_path: Optional[Path] = None) -> dict[str, list[str]]:
    categories = FILE_CATEGORIES.copy()

    if config_path is None:
        return categories

    if not config_path.exists():
        print(f"Warning: Config file not found: {config_path}")
        return categories

    with config_path.open("r", encoding="utf-8") as config_file:
        custom_categories = json.load(config_file)

    for category, extensions in custom_categories.items():
        categories[category] = [extension.lower() for extension in extensions]

    return categories    
    
def get_category(file_path: Path, categories: dict[str, list[str]]) -> str:
    file_extension = file_path.suffix.lower()

    for category, extensions in categories.items():
        if file_extension in extensions:
            return category

    return "Others"


def scan_folder(folder_path: Path, categories: dict[str, list[str]]) -> None:
    print(f"Scanning folder: {folder_path}")
    print("-" * 40)

    for item in folder_path.iterdir():
        if item.is_file():
            category = get_category(item, categories)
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
                   
def organize_folder(folder_path: Path, categories: dict[str ,list[str]], dry_run: bool = False) -> list[tuple[str, str]]:
    moved_files=[]
    
    print(f"Organizing folder: {folder_path}")
    print("-" * 40)

    for item in folder_path.iterdir():
        if item.is_file():
            category = get_category(item, categories)
            category_folder = folder_path / category
            destination = category_folder / item.name

            category_folder.mkdir(exist_ok=True)

            final_destination = create_unique_path(destination)
            
            moved_files.append((str(item),str(final_destination)))
            
            if dry_run:
                print(f"[DRY RUN] {item.name} -> {category}/{final_destination.name}")
                logging.info(f"Dry run: {item} -> {final_destination}")
                continue
            
            shutil.move(str(item), str(final_destination))
            logging.info(f"Dry run: {item} -> {final_destination}")
            
            print(f"Moved: {item.name} -> {category}/{final_destination.name}")
    return moved_files         

def create_report(moved_files: list[tuple[str, str]]) -> None:
    reports_folder = Path("reports")
    reports_folder.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    report_path = reports_folder / f"organizer_report_{timestamp}.txt"

    with report_path.open("w", encoding="utf-8") as report:
        report.write("Smart File Organizer Report\n")
        report.write("=" * 35 + "\n\n")
        report.write(f"Total files processed: {len(moved_files)}\n\n")

        for old_path, new_path in moved_files:
            report.write(f"{old_path} -> {new_path}\n")

    logging.info(f"\nReport created: {report_path}")
    print(f"\nReport created: {report_path}")
    
    
def create_csv_report(moved_files: list[tuple[str, str]]) -> None:
    reports_folder = Path("reports")
    reports_folder.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    report_path = reports_folder / f"organizer_report_{timestamp}.csv"

    with report_path.open("w", encoding="utf-8", newline="") as csv_file:
        writer = csv.writer(csv_file)

        writer.writerow(["old_path", "new_path"])

        for old_path, new_path in moved_files:
            writer.writerow([old_path, new_path])

    logging.info(f"CSV report created: {report_path}")
    print(f"CSV report created: {report_path}")
    
    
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
    
    parser.add_argument(
    "--report",
    action="store_true",
    help="Create a report with all processed files."
    )
    
    parser.add_argument(
    "--csv",
    action="store_true",
    help="Create a CSV report with all processed files."
    )
    
    parser.add_argument(
    "--config",
    help="Path to a JSON file with custom file categories."
    ) 
    args = parser.parse_args()

    folder_path = Path(args.folder).expanduser()

    if not folder_path.exists():
        print("Error: This folder does not exist.")
        return

    if not folder_path.is_dir():
        print("Error: This path is not a folder.")
        return

    setup_logging()
    logging.info(f"Started organizer for folder: {folder_path}")
    
    config_path = Path(args.config).expanduser() if args.config else None
    categories = load_categories(config_path)
    
    print("Smart File Organizer")
    moved_files = organize_folder(folder_path, categories, args.dry_run)
    
    report_created = False
    csv_report_created = False
    
    if args.report:
        create_report(moved_files)
        report_created = True
    
    if args.csv:
        create_csv_report(moved_files)
        csv_report_created = True    
        
    print("\nSummary")
    print("-" * 40)
    print(f"Mode: {'dry-run' if args.dry_run else 'organize'}")
    print(f"Text Report: {'created' if report_created else 'not requested'}")
    print(f"CSV report: {'created' if report_created else 'not requested'}")
    print(f"Files processed: {len(moved_files)}")
    print("Done.")

if __name__ == "__main__":
    main()
from pathlib import Path
import argparse


def scan_folder(folder_path: Path):
    print(f"Scanning folder: {folder_path}")
    print("-" * 40)

    for item in folder_path.iterdir():
        if item.is_file():
            print(f"File: {item.name}")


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
    scan_folder(folder_path)


if __name__ == "__main__":
    main()
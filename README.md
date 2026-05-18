# Smart File Organizer

Smart File Organizer is a Python command-line tool that organizes files inside a folder based on their file type.

The goal of this project is to automate a common task: cleaning up messy folders such as Downloads, Desktop, or project folders.

## Features

- Organizes files into categories such as Images, Documents, Music, Videos, Code, Archives, and Others
- Detects file categories based on file extensions
- Creates category folders automatically
- Moves files to the correct folder
- Handles duplicate filenames safely
- Supports dry-run mode to preview changes before moving files
- Supports report mode to generate a text report with processed files
- Logs actions to an `organizer.log` file
- Shows a final summary with processed files, mode, and report status
- Uses only built-in Python libraries
- Supports custom file categories using a JSON configuration file
- Includes unit tests with `pytest`
- Runs automated tests with GitHub Actions
- Supports CSV report export

## Technologies Used

- Python 3
- pathlib
- argparse
- shutil
- datetime
- Git / GitHub
- logging 
- JSON
- pytest
- YAML
- GitHub Actions
- Python csv module

## Project Structure

```text
smart-file-organizer/
│
├── src/
│   └── organizer.py
│
├── reports/
│
├── config.example.json
├── README.md
├── .gitignore
├── requirements.txt
└── LICENSE
```

## How It Works

The script scans a folder, checks each file's extension, decides the correct category, creates the category folder if needed, and moves the file there.

Example:

```text
photo.png  -> Images/
notes.pdf  -> Documents/
song.mp3   -> Music/
code.py    -> Code/
random.xyz -> Others/
```

## How to Run

Clone the repository:

```bash
git clone https://github.com/grvizhna-code/smart-file-organizer.git
cd smart-file-organizer
```

Run the script:

```bash
python src/organizer.py path/to/folder
```

Example:

```bash
python src/organizer.py test_folder
```
## Running Tests

This project uses `pytest` for unit testing.

Install the required dependencies:

```bash
python3 -m pip install -r requirements.txt
```

Run the tests:

```bash
python3 -m pytest
```

Example result:

```text
6 passed
```

The tests check important parts of the project, such as:

- File category detection
- Duplicate filename handling
- Custom JSON category loading

This helps ensure that future changes do not break the existing functionality.

## Continuous Integration

This project uses GitHub Actions to run the test suite automatically.

The workflow runs on:

- Pull requests
- Pushes to the `main` branch

The workflow installs the project dependencies and runs:

```bash
python -m pytest

## Dry Run Mode

Dry-run mode previews what the program would do without actually moving any files.

```bash
python src/organizer.py test_folder --dry-run
```

Example output:

```text
[DRY RUN] photo.png -> Images/photo.png
[DRY RUN] notes.pdf -> Documents/notes.pdf
[DRY RUN] song.mp3 -> Music/song.mp3
```

## Report Mode

Report mode creates a `.txt` report inside the `reports/` folder.

```bash
python src/organizer.py test_folder --report
```

Example report content:

```text
Smart File Organizer Report
===================================

Total files processed: 5

test_folder/photo.png -> test_folder/Images/photo.png
test_folder/notes.pdf -> test_folder/Documents/notes.pdf
test_folder/song.mp3 -> test_folder/Music/song.mp3
```

You can also combine dry-run and report mode:

```bash
python src/organizer.py test_folder --dry-run --report
```
## Custom Categories

The tool supports custom file categories using a JSON configuration file.

This allows users to define their own categories without editing the Python code.

Example `config.example.json`:

```json
{
  "Design": [".psd", ".ai", ".fig"],
  "Ebooks": [".epub", ".mobi"],
  "Notebooks": [".ipynb"],
  "Data": [".json", ".xml", ".yaml", ".yml"]
}
```

Run the organizer with a custom config file:

```bash
python src/organizer.py test_folder --config config.example.json
```

You can also combine it with dry-run mode:

```bash
python src/organizer.py test_folder --config config.example.json --dry-run
```

Example output:

```text
[DRY RUN] design.fig -> Design/design.fig
[DRY RUN] book.epub -> Ebooks/book.epub
[DRY RUN] notebook.ipynb -> Notebooks/notebook.ipynb
[DRY RUN] data.json -> Data/data.json
```


## CSV Report Mode

CSV report mode creates a `.csv` report inside the `reports/` folder.

```bash
python src/organizer.py test_folder --report --csv
```

Example CSV output:

```csv
old_path,new_path
test_folder/photo.png,test_folder/Images/photo.png
test_folder/notes.pdf,test_folder/Documents/notes.pdf
```

CSV reports can be opened with spreadsheet tools such as Excel, Numbers, or Google Sheets.



## Logging

The tool creates an `organizer.log` file that stores useful information about each run.

Example log entries:

```text
2026-05-18 11:41:29,385 - INFO - Started organizer for folder: test_folder
2026-05-18 11:41:29,385 - INFO - Moved: test_folder/photo.png -> test_folder/Images/photo.png
2026-05-18 11:41:29,386 - INFO - Report created: reports/organizer_report_2026-05-18_11-41-29.txt
```

## Duplicate Filename Handling

If a file with the same name already exists in the destination folder, the script creates a new safe filename.

Example:

```text
photo.png
photo_1.png
photo_2.png
```

This prevents files from being overwritten accidentally.

## Example

Before running the script:

```text
test_folder/
├── photo.png
├── notes.pdf
├── song.mp3
├── code.py
└── random.xyz
```

After running the script:

```text
test_folder/
├── Images/
│   └── photo.png
├── Documents/
│   └── notes.pdf
├── Music/
│   └── song.mp3
├── Code/
│   └── code.py
└── Others/
    └── random.xyz
```

## What I Learned

While building this project, I practiced:

- Working with files and folders in Python
- Using `pathlib` for clean path handling
- Using `argparse` to create command-line arguments
- Moving files with `shutil`
- Handling duplicate filenames safely
- Creating reports with timestamps
- Writing cleaner functions with specific responsibilities
- Using Git commits to track project progress

## Future Improvements

- Add an undo feature
- Add a simple graphical interface
- Export reports as CSV
- Add recursive folder organization
## License

This project is licensed under the MIT License.
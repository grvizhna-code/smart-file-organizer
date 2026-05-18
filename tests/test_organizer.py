from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parents[1] / "src"))

from organizer import get_category, create_unique_path, load_categories


def test_get_category_returns_images_for_png():
    categories = {
        "Images": [".jpg", ".png"],
        "Documents": [".pdf", ".txt"],
    }

    result = get_category(Path("photo.png"), categories)

    assert result == "Images"


def test_get_category_returns_documents_for_pdf():
    categories = {
        "Images": [".jpg", ".png"],
        "Documents": [".pdf", ".txt"],
    }

    result = get_category(Path("notes.pdf"), categories)

    assert result == "Documents"


def test_get_category_returns_others_for_unknown_extension():
    categories = {
        "Images": [".jpg", ".png"],
        "Documents": [".pdf", ".txt"],
    }

    result = get_category(Path("file.xyz"), categories)

    assert result == "Others"


def test_create_unique_path_returns_original_when_file_does_not_exist(tmp_path):
    destination = tmp_path / "photo.png"

    result = create_unique_path(destination)

    assert result == destination


def test_create_unique_path_adds_number_when_file_exists(tmp_path):
    existing_file = tmp_path / "photo.png"
    existing_file.touch()

    result = create_unique_path(existing_file)

    assert result == tmp_path / "photo_1.png"


def test_load_categories_uses_custom_config(tmp_path):
    config_file = tmp_path / "config.json"
    config_file.write_text(
        """
{
  "Design": [".fig", ".psd"],
  "Ebooks": [".epub", ".mobi"]
}
""",
        encoding="utf-8"
    )

    categories = load_categories(config_file)

    assert categories["Design"] == [".fig", ".psd"]
    assert categories["Ebooks"] == [".epub", ".mobi"]
"""JSON-based permanent storage for student records."""
import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_DATA_FILE = PROJECT_ROOT / "data" / "students.json"


def load_data(file_path=DEFAULT_DATA_FILE):
    """Load student records. Return an empty list if the file does not exist."""
    path = Path(file_path)
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        save_data([], path)
        return []
    try:
        with path.open("r", encoding="utf-8") as file:
            records = json.load(file)
        if not isinstance(records, list):
            raise ValueError("The data file must contain a JSON list.")
        return records
    except json.JSONDecodeError as exc:
        raise ValueError(f"Student data file contains invalid JSON: {exc}") from exc


def save_data(records, file_path=DEFAULT_DATA_FILE):
    """Write all records to JSON using a temporary file to avoid partial writes."""
    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary_path = path.with_suffix(path.suffix + ".tmp")
    with temporary_path.open("w", encoding="utf-8") as file:
        json.dump(records, file, indent=4, ensure_ascii=False)
    temporary_path.replace(path)

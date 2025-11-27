import json
import os
from datetime import datetime
from typing import Any, Dict

DATA_FILE = "data.json"
DEFAULT_DATA = {"users": [], "posts": [], "comments": []}


def _ensure_file() -> None:
    """Create the JSON database file with default structure if it is missing or invalid."""
    if not os.path.exists(DATA_FILE):
        _write_data(DEFAULT_DATA)
        return

    try:
        data = _read_data()
    except (json.JSONDecodeError, OSError):
        backup_name = f"{DATA_FILE}.{datetime.now().strftime('%Y%m%d%H%M%S')}.bak"
        try:
            os.replace(DATA_FILE, backup_name)
        except OSError:
            pass
        _write_data(DEFAULT_DATA)
        return

    if not isinstance(data, dict):
        _write_data(DEFAULT_DATA)
        return

    for key in DEFAULT_DATA:
        data.setdefault(key, DEFAULT_DATA[key])

    _write_data(data)


def _read_data() -> Dict[str, Any]:
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def _write_data(data: Dict[str, Any]) -> None:
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def load_data() -> Dict[str, Any]:
    _ensure_file()
    return _read_data()


def save_data(data: Dict[str, Any]) -> None:
    _ensure_file()
    _write_data(data)



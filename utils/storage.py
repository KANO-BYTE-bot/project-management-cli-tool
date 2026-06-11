import json


DEFAULT_DATA_FILE = "data/project_data.json"


def save_data(data, file_path=DEFAULT_DATA_FILE):
    """Persist JSON data to disk."""
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2)


def load_data(file_path=DEFAULT_DATA_FILE):
    """Load JSON data from disk, returning an empty structure if the file is missing."""
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return {"users": [], "projects": [], "tasks": []}
    except json.JSONDecodeError:
        return {"users": [], "projects": [], "tasks": []}

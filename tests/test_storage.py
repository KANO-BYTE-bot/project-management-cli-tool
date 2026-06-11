import json

from utils.storage import save_data, load_data


def test_save_and_load_persist_json(tmp_path):
    data_file = tmp_path / "project_data.json"

    payload = {"users": [{"id": 1, "name": "Alex", "email": "alex@example.com"}]}
    save_data(payload, str(data_file))

    assert json.loads(data_file.read_text()) == payload

    loaded = load_data(str(data_file))
    assert loaded == payload

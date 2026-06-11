import cli


def test_add_task_uses_user_id_for_assignment(tmp_path, monkeypatch):
    data_file = tmp_path / "project_data.json"
    monkeypatch.setattr(cli, "DEFAULT_DATA_FILE", str(data_file))

    cli.main(["add-user", "--name", "Alex", "--email", "alex@example.com"])
    cli.main(["add-project", "--user", "Alex", "--title", "CLI Tool", "--description", "Build CLI", "--due-date", "2026-06-20"])
    cli.main(["add-task", "--project", "CLI Tool", "--title", "Implement add-task", "--assigned-to", "Alex"])

    data = cli.load_data(str(data_file))
    task = data["tasks"][0]

    assert task["assigned_to"] == 1

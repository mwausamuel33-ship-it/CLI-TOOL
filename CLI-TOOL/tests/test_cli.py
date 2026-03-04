"""Tests for CLI command flow."""

from main import run_cli
from storage.json_storage import JSONStorage


def test_cli_add_user_and_project_and_task(tmp_path) -> None:
    """CLI should add user/project/task and persist data."""
    store = JSONStorage(str(tmp_path / "db.json"))

    assert run_cli(["add-user", "--name", "Alex", "--email", "alex@mail.com"], store=store) == 0
    assert run_cli(["add-project", "--user", "Alex", "--title", "CLI Tool"], store=store) == 0
    assert run_cli(
        [
            "add-task",
            "--project",
            "CLI Tool",
            "--title",
            "Implement add-task",
            "--assigned-to",
            "Alex",
        ],
        store=store,
    ) == 0

    users = store.load_users()
    assert len(users) == 1
    assert users[0].projects[0].tasks[0].title == "Implement add-task"


def test_cli_complete_task(tmp_path) -> None:
    """CLI complete-task command should update task status."""
    store = JSONStorage(str(tmp_path / "db.json"))

    run_cli(["add-user", "--name", "A", "--email", "a@mail.com"], store=store)
    run_cli(["add-project", "--user", "A", "--title", "P"], store=store)
    run_cli(["add-task", "--project", "P", "--title", "T", "--assigned-to", "A"], store=store)

    result = run_cli(["complete-task", "--project", "P", "--title", "T"], store=store)
    assert result == 0

    users = store.load_users()
    assert users[0].projects[0].tasks[0].status == "Completed"

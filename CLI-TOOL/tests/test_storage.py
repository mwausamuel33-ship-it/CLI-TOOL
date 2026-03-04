"""Unit tests for JSON storage."""

from models.project import Project
from models.task import Task
from models.user import User
from storage.json_storage import JSONStorage


def test_storage_save_then_load(tmp_path) -> None:
    """Saved users should load back with nested projects and tasks."""
    db_file = tmp_path / "db.json"
    store = JSONStorage(str(db_file))

    user = User("Alex", "alex@mail.com")
    project = Project("CLI")
    project.add_task(Task("Write tests", "Alex"))
    user.add_project(project)

    store.save_users([user])
    loaded = store.load_users()

    assert len(loaded) == 1
    assert loaded[0].name == "Alex"
    assert loaded[0].projects[0].title == "CLI"
    assert loaded[0].projects[0].tasks[0].title == "Write tests"


def test_storage_handles_bad_json(tmp_path) -> None:
    """Bad JSON should not crash loader; should return empty list."""
    db_file = tmp_path / "broken.json"
    db_file.write_text("{bad json", encoding="utf-8")
    store = JSONStorage(str(db_file))
    assert store.load_users() == []

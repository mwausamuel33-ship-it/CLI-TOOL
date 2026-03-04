"""Unit tests for model classes."""

import pytest

from models.person import Person
from models.project import Project
from models.task import Task
from models.user import User


def test_user_inherits_from_person() -> None:
    """User should inherit base fields from Person."""
    user = User("Alex", "alex@mail.com")
    assert isinstance(user, Person)
    assert user.name == "Alex"


def test_user_project_task_relationships() -> None:
    """User can have projects and projects can have tasks."""
    user = User("Sam", "sam@mail.com")
    project = Project("CLI Tool", "School project")
    task = Task("Build command", "Sam")

    user.add_project(project)
    project.add_task(task)

    assert len(user.projects) == 1
    assert len(project.tasks) == 1
    assert project.get_task("Build command") == task


def test_complete_task_updates_project_status() -> None:
    """Project should become completed when all tasks are completed."""
    project = Project("Tracker")
    t1 = Task("A", "Sam")
    t2 = Task("B", "Sam")
    project.add_task(t1)
    project.add_task(t2)

    t1.mark_complete()
    project.refresh_status()
    assert project.status == "Active"

    t2.mark_complete()
    project.refresh_status()
    assert project.status == "Completed"


def test_invalid_email_raises_error() -> None:
    """User email setter should reject invalid values."""
    with pytest.raises(ValueError):
        User("Alex", "bad-email")


def test_invalid_task_status_raises_error() -> None:
    """Task status setter should reject unsupported values."""
    task = Task("Test", "Alex")
    with pytest.raises(ValueError):
        task.status = "Done"

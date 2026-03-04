"""Helper functions used by the CLI commands."""

from __future__ import annotations

from models.project import Project
from models.task import Task
from models.user import User

try:
    from rich.console import Console
    from rich.table import Table

    console = Console()
except Exception:  # pragma: no cover
    console = None
    Table = None


def print_success(message: str) -> None:
    """Print success message (green when rich is available)."""
    if console:
        console.print(f"[green]{message}[/green]")
    else:
        print(message)


def print_error(message: str) -> None:
    """Print error message (red when rich is available)."""
    if console:
        console.print(f"[red]{message}[/red]")
    else:
        print(message)


def find_user(users: list[User], name: str) -> User | None:
    """Find user by name (not case-sensitive)."""
    for user in users:
        if user.name.lower() == name.lower():
            return user
    return None


def find_project(users: list[User], title: str) -> tuple[User | None, Project | None]:
    """Find project in all users and return (owner, project)."""
    for user in users:
        for project in user.projects:
            if project.title.lower() == title.lower():
                return user, project
    return None, None


def find_task(project: Project, title: str) -> Task | None:
    """Find task in a project by title."""
    for task in project.tasks:
        if task.title.lower() == title.lower():
            return task
    return None


def show_users(users: list[User]) -> None:
    """Show users either in rich table or plain text."""
    if not users:
        print_error("No users found")
        return

    if console and Table:
        table = Table(title="Users")
        table.add_column("ID")
        table.add_column("Name")
        table.add_column("Email")
        table.add_column("Projects")
        for user in users:
            table.add_row(str(user.id), user.name, user.email, str(len(user.projects)))
        console.print(table)
        return

    for user in users:
        print(f"{user.id}: {user.name} ({user.email}) - {len(user.projects)} projects")


def show_projects(rows: list[tuple[str, Project]]) -> None:
    """Show projects from rows shaped like (owner_name, project)."""
    if not rows:
        print_error("No projects found")
        return

    if console and Table:
        table = Table(title="Projects")
        table.add_column("Owner")
        table.add_column("Title")
        table.add_column("Due Date")
        table.add_column("Status")
        for owner, project in rows:
            due = project.due_date if project.due_date else "N/A"
            table.add_row(owner, project.title, due, project.status)
        console.print(table)
        return

    for owner, project in rows:
        print(f"{owner} -> {project.title} ({project.status})")


def show_tasks(project: Project) -> None:
    """Show all tasks for one project."""
    if not project.tasks:
        print_error("No tasks found")
        return

    if console and Table:
        table = Table(title=f"Tasks: {project.title}")
        table.add_column("ID")
        table.add_column("Title")
        table.add_column("Assigned To")
        table.add_column("Status")
        table.add_column("Contributors")
        for task in project.tasks:
            members = ", ".join(task.contributors) if task.contributors else "-"
            table.add_row(str(task.id), task.title, task.assigned_to, task.status, members)
        console.print(table)
        return

    for task in project.tasks:
        print(f"{task.id}: {task.title} - {task.status}")

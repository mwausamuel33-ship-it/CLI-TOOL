"""Utility functions for the project management CLI tool."""

from rich.console import Console
from rich.table import Table
from rich.prompt import Prompt, Confirm
from rich.panel import Panel
from rich import box

console = Console()

def print_header(title):
    """Print a formatted header."""
    console.print(f"\n[bold blue]{title}[/bold blue]")
    console.print("-" * len(title))

def print_success(message):
    """Print a success message."""
    console.print(f"[green]✓ {message}[/green]")

def print_error(message):
    """Print an error message."""
    console.print(f"[red]✗ {message}[/red]")

def print_info(message):
    """Print an informational message."""
    console.print(f"[yellow]ℹ {message}[/yellow]")

def get_user_input(prompt, required=True):
    """Get user input with optional validation."""
    while True:
        value = Prompt.ask(f"[bold]{prompt}[/bold]")
        if not value and required:
            console.print("[red]This field is required.[/red]")
            continue
        return value

def get_yes_no(prompt):
    """Get a yes/no answer from user."""
    return Confirm.ask(f"[bold]{prompt}[/bold]")

def display_user_table(users):
    """Display users in a formatted table."""
    if not users:
        console.print("[yellow]No users found.[/yellow]")
        return

    table = Table(title="Users", box=box.ROUNDED)
    table.add_column("Name", style="cyan", no_wrap=True)
    table.add_column("Email", style="white")
    table.add_column("Type", style="magenta")
    table.add_column("Projects", style="green")

    for user in users:
        project_count = str(user.get_project_count())
        user_type = getattr(user, 'user_type', 'User')
        table.add_row(user.name, user.email, user_type, project_count)

    console.print(table)

def display_project_table(projects):
    """Display projects in a formatted table."""
    if not projects:
        console.print("[yellow]No projects found.[/yellow]")
        return

    table = Table(title="Projects", box=box.ROUNDED)
    table.add_column("Title", style="cyan", no_wrap=True)
    table.add_column("Description", style="white", max_width=40)
    table.add_column("Status", style="magenta")
    table.add_column("Tasks", style="green")

    for project in projects:
        task_summary = project.get_task_status_summary()
        table.add_row(project.title, project.description, project.status, task_summary)

    console.print(table)

def display_task_table(tasks):
    """Display tasks in a formatted table."""
    if not tasks:
        console.print("[yellow]No tasks found.[/yellow]")
        return

    table = Table(title="Tasks", box=box.ROUNDED)
    table.add_column("Title", style="cyan", no_wrap=True)
    table.add_column("Assigned To", style="white")
    table.add_column("Priority", style="magenta")
    table.add_column("Status", style="green")

    for task in tasks:
        table.add_row(task.title, task.assigned_to, task.priority, task.status)

    console.print(table)

def find_user_by_name(users, name):
    """Find a user by name (case insensitive)."""
    for user in users:
        if user.name.lower() == name.lower():
            return user
    return None

def find_project_by_title(projects, title):
    """Find a project by title (case insensitive)."""
    for project in projects:
        if project.title.lower() == title.lower():
            return project
    return None

def validate_email(email):
    """Basic email validation."""
    return '@' in email and '.' in email

def validate_priority(priority):
    """Validate task priority."""
    return priority.lower() in ['low', 'medium', 'high']

def validate_status(status):
    """Validate task status."""
    return status.lower() in ['pending', 'in progress', 'completed']
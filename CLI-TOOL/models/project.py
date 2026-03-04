"""Project model."""

from models.task import Task


class Project:
    """Project object that groups tasks under one title."""

    _next_id = 1

    def __init__(
        self,
        title: str,
        description: str = "",
        due_date: str = "",
        status: str = "Active",
        tasks: list[Task] | None = None,
        project_id: int | None = None,
    ) -> None:
        """Create project with optional description, due date, and tasks."""
        self.id = project_id if project_id is not None else Project._next_id
        if project_id is None:
            Project._next_id += 1

        self.title = title
        self.description = description
        self.due_date = due_date
        self.status = status
        self.tasks = tasks or []

    @property
    def title(self) -> str:
        """Return project title."""
        return self._title

    @title.setter
    def title(self, value: str) -> None:
        """Save project title (must not be blank)."""
        if not value or not value.strip():
            raise ValueError("Project title cannot be empty")
        self._title = value.strip()

    def add_task(self, task: Task) -> None:
        """Add task, unless another task with same title already exists."""
        if self.get_task(task.title):
            raise ValueError("Task with this title already exists in project")
        self.tasks.append(task)
        self.refresh_status()

    def get_task(self, title: str) -> Task | None:
        """Find task by title (case-insensitive)."""
        for task in self.tasks:
            if task.title.lower() == title.lower():
                return task
        return None

    def refresh_status(self) -> None:
        """Update project status based on current task states."""
        if not self.tasks:
            self.status = "Active"
            return
        all_complete = all(task.status == "Completed" for task in self.tasks)
        self.status = "Completed" if all_complete else "Active"

    def to_dict(self) -> dict:
        """Convert project (and tasks) into dict for JSON save."""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "due_date": self.due_date,
            "status": self.status,
            "tasks": [task.to_dict() for task in self.tasks],
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Project":
        """Rebuild Project from dictionary data."""
        tasks = [Task.from_dict(t) for t in data.get("tasks", [])]
        project = cls(
            title=data["title"],
            description=data.get("description", ""),
            due_date=data.get("due_date", ""),
            status=data.get("status", "Active"),
            tasks=tasks,
            project_id=data.get("id"),
        )
        if project.id is not None:
            cls.sync_next_id(project.id)
        return project

    @classmethod
    def sync_next_id(cls, current_id: int) -> None:
        """Move id counter forward after loading old records."""
        if current_id >= cls._next_id:
            cls._next_id = current_id + 1

    def __str__(self) -> str:
        """Simple text output for debugging/printing."""
        return f"{self.title} ({self.status}) - {len(self.tasks)} task(s)"

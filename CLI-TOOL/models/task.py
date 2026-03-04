"""Task model."""


class Task:
    """Task item that belongs to a project."""

    _next_id = 1
    ALLOWED_STATUS = {"Pending", "In Progress", "Completed"}

    def __init__(
        self,
        title: str,
        assigned_to: str,
        status: str = "Pending",
        contributors: list[str] | None = None,
        task_id: int | None = None,
    ) -> None:
        """Create task with title + assignee (+ optional contributors)."""
        self.id = task_id if task_id is not None else Task._next_id
        if task_id is None:
            Task._next_id += 1

        self.title = title
        self.assigned_to = assigned_to
        self.status = status
        self.contributors = contributors or []

    @property
    def title(self) -> str:
        """Return task title."""
        return self._title

    @title.setter
    def title(self, value: str) -> None:
        """Save task title (must not be blank)."""
        if not value or not value.strip():
            raise ValueError("Task title cannot be empty")
        self._title = value.strip()

    @property
    def status(self) -> str:
        """Return current task status."""
        return self._status

    @status.setter
    def status(self, value: str) -> None:
        """Save status, but only from the small allowed set."""
        clean = value.strip().title()
        if clean not in self.ALLOWED_STATUS:
            raise ValueError("Status must be Pending, In Progress, or Completed")
        self._status = clean

    def mark_complete(self) -> None:
        """Quick helper to set status to Completed."""
        self.status = "Completed"

    def add_contributor(self, name: str) -> None:
        """Add contributor name if it is non-empty and not duplicate."""
        clean = name.strip()
        if clean and clean not in self.contributors:
            self.contributors.append(clean)

    def to_dict(self) -> dict:
        """Convert task to dict for JSON save."""
        return {
            "id": self.id,
            "title": self.title,
            "assigned_to": self.assigned_to,
            "status": self.status,
            "contributors": self.contributors,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Task":
        """Rebuild task from dictionary data."""
        task = cls(
            title=data["title"],
            assigned_to=data.get("assigned_to", "Unassigned"),
            status=data.get("status", "Pending"),
            contributors=data.get("contributors", []),
            task_id=data.get("id"),
        )
        if task.id is not None:
            cls.sync_next_id(task.id)
        return task

    @classmethod
    def sync_next_id(cls, current_id: int) -> None:
        """Move id counter forward after loading older records."""
        if current_id >= cls._next_id:
            cls._next_id = current_id + 1

    def __str__(self) -> str:
        """Simple text version for printing/logging."""
        return f"[{self.status}] {self.title} (assigned to {self.assigned_to})"

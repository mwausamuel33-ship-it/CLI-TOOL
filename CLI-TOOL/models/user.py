"""User model."""

from models.person import Person
from models.project import Project


class User(Person):
    """User object that can own many projects."""

    _next_id = 1

    def __init__(
        self,
        name: str,
        email: str,
        projects: list[Project] | None = None,
        user_id: int | None = None,
    ) -> None:
        """Create a user and optionally attach preloaded projects."""
        safe_id = user_id if user_id is not None else User._next_id
        super().__init__(name=name, email=email, person_id=safe_id)
        if user_id is None:
            User._next_id += 1
        self.projects = projects or []

    def add_project(self, project: Project) -> None:
        """Add project, but block duplicate titles for same user."""
        if self.find_project(project.title):
            raise ValueError("Project with this title already exists for this user")
        self.projects.append(project)

    def find_project(self, title: str) -> Project | None:
        """Find project by title (case-insensitive)."""
        for project in self.projects:
            if project.title.lower() == title.lower():
                return project
        return None

    def to_dict(self) -> dict:
        """Convert user + nested projects to dict for JSON save."""
        base = super().to_dict()
        base["projects"] = [project.to_dict() for project in self.projects]
        return base

    @classmethod
    def from_dict(cls, data: dict) -> "User":
        """Rebuild User object from raw dict data."""
        projects = [Project.from_dict(p) for p in data.get("projects", [])]
        user = cls(
            name=data["name"],
            email=data["email"],
            projects=projects,
            user_id=data.get("id"),
        )
        if user.id is not None:
            cls.sync_next_id(user.id)
            Person.sync_next_id(user.id)
        return user

    @classmethod
    def sync_next_id(cls, current_id: int) -> None:
        """Move class id counter forward after loading existing users."""
        if current_id >= cls._next_id:
            cls._next_id = current_id + 1

    def __str__(self) -> str:
        """Simple text version shown in logs/debugging."""
        return f"{self.name} ({self.email}) - {len(self.projects)} project(s)"

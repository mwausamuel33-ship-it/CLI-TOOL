"""Small base class for people objects (mainly for User)."""


class Person:
    """Parent class with shared fields like name/email/id."""

    _next_id = 1

    def __init__(self, name: str, email: str, person_id: int | None = None) -> None:
        """Create one person and run basic validation through setters."""
        self.id = person_id if person_id is not None else Person._next_id
        if person_id is None:
            Person._next_id += 1
        self.name = name
        self.email = email

    @property
    def name(self) -> str:
        """Return saved name."""
        return self._name

    @name.setter
    def name(self, value: str) -> None:
        """Save cleaned name (cannot be blank)."""
        if not value or not value.strip():
            raise ValueError("Name cannot be empty")
        self._name = value.strip()

    @property
    def email(self) -> str:
        """Return email."""
        return self._email

    @email.setter
    def email(self, value: str) -> None:
        """Save email with a very simple sanity check."""
        clean = value.strip()
        if "@" not in clean or "." not in clean:
            raise ValueError("Email must look valid")
        self._email = clean

    def to_dict(self) -> dict:
        """Convert to dict so it can be saved as JSON later."""
        return {"id": self.id, "name": self.name, "email": self.email}

    @classmethod
    def sync_next_id(cls, current_id: int) -> None:
        """Move the class counter forward after loading old data."""
        if current_id >= cls._next_id:
            cls._next_id = current_id + 1

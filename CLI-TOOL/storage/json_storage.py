"""Simple JSON storage helpers."""

from __future__ import annotations

import json
import os

from models.user import User


class JSONStorage:
    """Save/load app data in one JSON file."""

    def __init__(self, file_path: str) -> None:
        """Store file path and create folder if needed."""
        self.file_path = file_path
        folder = os.path.dirname(self.file_path)
        if folder:
            os.makedirs(folder, exist_ok=True)

    def save_users(self, users: list[User]) -> None:
        """Write all users to disk as JSON."""
        payload = [user.to_dict() for user in users]
        with open(self.file_path, "w", encoding="utf-8") as f:
            json.dump(payload, f, indent=2)

    def load_users(self) -> list[User]:
        """Load users from JSON file. If broken, return []."""
        if not os.path.exists(self.file_path):
            return []

        try:
            with open(self.file_path, "r", encoding="utf-8") as f:
                raw = json.load(f)
        except (json.JSONDecodeError, OSError):
            return []

        if not isinstance(raw, list):
            return []

        users: list[User] = []
        for item in raw:
            try:
                users.append(User.from_dict(item))
            except (KeyError, TypeError, ValueError):
                # skip bad records instead of crashing whole load
                continue
        return users

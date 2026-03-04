class Task:
    """Represents a task within a project."""
    
    def __init__(self, title, assigned_to, description="", priority="Medium", status="Pending"):
        self.title = title
        self.assigned_to = assigned_to
        self.description = description
        self.priority = priority  # Low, Medium, High
        self.status = status  # Pending, In Progress, Completed

    def update_status(self, new_status):
        """Update the task status."""
        valid_statuses = ["Pending", "In Progress", "Completed"]
        if new_status in valid_statuses:
            self.status = new_status
            return True
        return False

    def update_priority(self, new_priority):
        """Update the task priority."""
        valid_priorities = ["Low", "Medium", "High"]
        if new_priority in valid_priorities:
            self.priority = new_priority
            return True
        return False

    def get_details(self):
        """Get detailed information about this task."""
        return f"Task: {self.title}\nAssigned to: {self.assigned_to}\nPriority: {self.priority}\nStatus: {self.status}\nDescription: {self.description}"

    def to_dict(self):
        return {
            "title": self.title, 
            "assigned_to": self.assigned_to, 
            "description": self.description,
            "priority": self.priority,
            "status": self.status
        }

    @classmethod
    def from_dict(cls, data):
        """Create a Task object from a dictionary."""
        return cls(
            data['title'], 
            data['assigned_to'], 
            data.get('description', ''),
            data.get('priority', 'Medium'),
            data.get('status', 'Pending')
        )

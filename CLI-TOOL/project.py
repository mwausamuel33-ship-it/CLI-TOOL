class Project:
    """Represents a project with tasks and metadata."""
    
    def __init__(self, title, description, status="Active", tasks=None):
        self.title = title
        self.description = description
        self.status = status  # Active, Completed, On Hold
        self.tasks = tasks if tasks else []
        self.task_count = 0

    def add_task(self, task_obj):
        """Add a task to this project."""
        self.tasks.append(task_obj)
        self.task_count += 1

    def remove_task(self, task_title):
        """Remove a task by title."""
        self.tasks = [task for task in self.tasks if task.title != task_title]

    def get_task_by_title(self, title):
        """Find a task by its title."""
        for task in self.tasks:
            if task.title == title:
                return task
        return None

    def get_task_status_summary(self):
        """Get a summary of task completion status."""
        total_tasks = len(self.tasks)
        if total_tasks == 0:
            return "No tasks"
        
        completed = sum(1 for task in self.tasks if task.status == "Completed")
        in_progress = sum(1 for task in self.tasks if task.status == "In Progress")
        pending = sum(1 for task in self.tasks if task.status == "Pending")
        
        return f"Total: {total_tasks}, Completed: {completed}, In Progress: {in_progress}, Pending: {pending}"

    def mark_complete(self):
        """Mark project as completed if all tasks are done."""
        if all(task.status == "Completed" for task in self.tasks):
            self.status = "Completed"
            return True
        return False

    def to_dict(self):
        return {
            "title": self.title,
            "description": self.description,
            "status": self.status,
            "task_count": self.task_count,
            "tasks": [t.to_dict() for t in self.tasks]
        }

    @classmethod
    def from_dict(cls, data):
        """Create a Project object from a dictionary."""
        project = cls(data['title'], data['description'], data.get('status', 'Active'))
        project.task_count = data.get('task_count', 0)
        return project

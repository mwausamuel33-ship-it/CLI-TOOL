class User:
    """Base class for all users in the project management system."""
    
    def __init__(self, name, email, projects=None):
        self.name = name
        self.email = email
        self.projects = projects if projects else []
        self.user_type = "User"

    def add_project(self, project):
        """Add a project to this user's list of projects."""
        self.projects.append(project)

    def get_project_count(self):
        """Return the number of projects this user has."""
        return len(self.projects)

    def to_dict(self):
        return {
            "name": self.name, 
            "email": self.email, 
            "user_type": self.user_type,
            "projects": [p.to_dict() for p in self.projects]
        }

    @classmethod
    def from_dict(cls, data):
        """Create a User object from a dictionary."""
        user = cls(data['name'], data['email'])
        user.user_type = data.get('user_type', 'User')
        return user


class Manager(User):
    """Manager class that inherits from User with additional privileges."""
    
    def __init__(self, name, email, department="General", projects=None):
        super().__init__(name, email, projects)
        self.department = department
        self.user_type = "Manager"

    def assign_task(self, project, task, assignee):
        """Assign a task to a specific project and user."""
        if project in self.projects:
            project.add_task(task)
            task.assigned_to = assignee
            return True
        return False

    def get_team_status(self):
        """Get a summary of all projects and their tasks."""
        summary = f"Manager: {self.name} ({self.department})\n"
        summary += f"Total Projects: {self.get_project_count()}\n"
        for project in self.projects:
            summary += f"  - {project.title}: {len(project.tasks)} tasks\n"
        return summary

    def to_dict(self):
        data = super().to_dict()
        data['department'] = self.department
        return data

    @classmethod
    def from_dict(cls, data):
        """Create a Manager object from a dictionary."""
        manager = cls(data['name'], data['email'], data.get('department', 'General'))
        manager.user_type = data.get('user_type', 'Manager')
        return manager

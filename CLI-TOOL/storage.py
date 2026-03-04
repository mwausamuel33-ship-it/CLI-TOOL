import json
import os
from user import User, Manager
from project import Project
from task import Task

class Storage:
    """Handles saving and loading data from JSON files with error handling."""
    
    def __init__(self, file_path="data/database.json"):
        self.file_path = file_path
        # Create directory if it doesn't exist
        os.makedirs(os.path.dirname(self.file_path), exist_ok=True)

    def save_all(self, users):
        """Save all users and their data to the JSON file."""
        try:
            # Convert all users to dictionaries
            json_data = []
            for user in users:
                if hasattr(user, 'user_type') and user.user_type == "Manager":
                    json_data.append(user.to_dict())
                else:
                    # For backward compatibility with old User objects
                    json_data.append({
                        "name": user.name,
                        "email": user.email,
                        "user_type": getattr(user, 'user_type', 'User'),
                        "projects": [p.to_dict() for p in user.projects]
                    })
            
            with open(self.file_path, "w") as f:
                json.dump(json_data, f, indent=4)
            return True
        except IOError as e:
            print(f"Error saving data to {self.file_path}: {e}")
            return False
        except Exception as e:
            print(f"Unexpected error while saving: {e}")
            return False

    def load_all(self):
        """Load all users and their data from the JSON file."""
        if not os.path.exists(self.file_path):
            print(f"Database file {self.file_path} not found. Starting with empty data.")
            return []

        try:
            with open(self.file_path, "r") as f:
                raw_data = json.load(f)
                
                users = []
                for u_dict in raw_data:
                    # Create appropriate user type based on user_type field
                    if u_dict.get('user_type') == 'Manager':
                        user = Manager.from_dict(u_dict)
                    else:
                        user = User.from_dict(u_dict)
                    
                    # Load projects
                    for p_dict in u_dict.get('projects', []):
                        project = Project.from_dict(p_dict)
                        
                        # Load tasks
                        for t_dict in p_dict.get('tasks', []):
                            task = Task.from_dict(t_dict)
                            project.add_task(task)
                        
                        user.projects.append(project)
                    
                    users.append(user)
                return users
        except json.JSONDecodeError as e:
            print(f"Error: Database file is corrupted. {e}")
            print("Starting with empty data. You may want to restore from a backup.")
            return []
        except KeyError as e:
            print(f"Error: Missing expected data field: {e}")
            return []
        except Exception as e:
            print(f"Unexpected error while loading data: {e}")
            return []

    def backup_data(self):
        """Create a backup of the current data."""
        if not os.path.exists(self.file_path):
            return False
        
        backup_path = self.file_path.replace('.json', '_backup.json')
        try:
            with open(self.file_path, 'r') as original:
                with open(backup_path, 'w') as backup:
                    backup.write(original.read())
            return True
        except Exception as e:
            print(f"Error creating backup: {e}")
            return False

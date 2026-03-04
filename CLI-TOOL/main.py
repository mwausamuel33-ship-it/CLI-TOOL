"""Main CLI file for the mini project tracker."""

from __future__ import annotations

import argparse
import os

from models.project import Project
from models.task import Task
from models.user import User
from storage.json_storage import JSONStorage
from utils.helpers import (
    find_project,
    find_task,
    find_user,
    print_error,
    print_success,
    show_projects,
    show_tasks,
    show_users,
)


def default_storage() -> JSONStorage:
    """Build storage object using the default local JSON path."""
    base_dir = os.path.dirname(__file__)
    db_path = os.path.join(base_dir, "data", "database.json")
    return JSONStorage(db_path)


def build_parser() -> argparse.ArgumentParser:
    """Set up argparse commands."""
    parser = argparse.ArgumentParser(description="Project Management CLI")
    sub = parser.add_subparsers(dest="command")

    add_user = sub.add_parser("add-user", help="Create a user")
    add_user.add_argument("--name", required=True)
    add_user.add_argument("--email", required=True)

    sub.add_parser("list-users", help="Show all users")

    add_project = sub.add_parser("add-project", help="Add project to user")
    add_project.add_argument("--user", required=True)
    add_project.add_argument("--title", required=True)
    add_project.add_argument("--description", default="")
    add_project.add_argument("--due-date", default="")

    list_projects = sub.add_parser("list-projects", help="List projects")
    list_projects.add_argument("--user", default="")

    search = sub.add_parser("search-projects", help="Search project by keyword")
    search.add_argument("--keyword", required=True)

    add_task = sub.add_parser("add-task", help="Add task to a project")
    add_task.add_argument("--project", required=True)
    add_task.add_argument("--title", required=True)
    add_task.add_argument("--assigned-to", required=True)
    add_task.add_argument("--contributors", nargs="*", default=[])

    list_tasks = sub.add_parser("list-tasks", help="List tasks under one project")
    list_tasks.add_argument("--project", required=True)

    complete = sub.add_parser("complete-task", help="Mark one task complete")
    complete.add_argument("--project", required=True)
    complete.add_argument("--title", required=True)

    update = sub.add_parser("update-task", help="Update task status")
    update.add_argument("--project", required=True)
    update.add_argument("--title", required=True)
    update.add_argument("--status", required=True)

    return parser


def run_cli(argv: list[str] | None = None, store: JSONStorage | None = None) -> int:
    """Run one CLI command and return an exit code."""
    parser = build_parser()
    args = parser.parse_args(argv)

    if not args.command:
        parser.print_help()
        return 0

    storage = store or default_storage()
    users = storage.load_users()

    if args.command == "add-user":
        if find_user(users, args.name):
            print_error("User already exists")
            return 1
        try:
            user = User(args.name, args.email)
            users.append(user)
            storage.save_users(users)
            print_success(f"User '{user.name}' created")
            return 0
        except ValueError as err:
            print_error(str(err))
            return 1

    if args.command == "list-users":
        show_users(users)
        return 0

    if args.command == "add-project":
        owner = find_user(users, args.user)
        if not owner:
            print_error("User not found")
            return 1
        try:
            project = Project(args.title, args.description, args.due_date)
            owner.add_project(project)
            storage.save_users(users)
            print_success(f"Project '{project.title}' added to {owner.name}")
            return 0
        except ValueError as err:
            print_error(str(err))
            return 1

    if args.command == "list-projects":
        rows = []
        if args.user:
            owner = find_user(users, args.user)
            if not owner:
                print_error("User not found")
                return 1
            rows = [(owner.name, project) for project in owner.projects]
        else:
            for owner in users:
                for project in owner.projects:
                    rows.append((owner.name, project))
        show_projects(rows)
        return 0

    if args.command == "search-projects":
        rows = []
        keyword = args.keyword.lower()
        for owner in users:
            for project in owner.projects:
                text = f"{project.title} {project.description}".lower()
                if keyword in text:
                    rows.append((owner.name, project))
        show_projects(rows)
        return 0

    if args.command == "add-task":
        _, project = find_project(users, args.project)
        if not project:
            print_error("Project not found")
            return 1
        try:
            task = Task(args.title, args.assigned_to, contributors=args.contributors)
            project.add_task(task)
            storage.save_users(users)
            print_success(f"Task '{task.title}' added")
            return 0
        except ValueError as err:
            print_error(str(err))
            return 1

    if args.command == "list-tasks":
        _, project = find_project(users, args.project)
        if not project:
            print_error("Project not found")
            return 1
        show_tasks(project)
        return 0

    if args.command == "complete-task":
        _, project = find_project(users, args.project)
        if not project:
            print_error("Project not found")
            return 1
        task = find_task(project, args.title)
        if not task:
            print_error("Task not found")
            return 1
        task.mark_complete()
        project.refresh_status()
        storage.save_users(users)
        print_success(f"Task '{task.title}' marked complete")
        return 0

    if args.command == "update-task":
        _, project = find_project(users, args.project)
        if not project:
            print_error("Project not found")
            return 1
        task = find_task(project, args.title)
        if not task:
            print_error("Task not found")
            return 1
        try:
            task.status = args.status
            project.refresh_status()
            storage.save_users(users)
            print_success(f"Task '{task.title}' updated")
            return 0
        except ValueError as err:
            print_error(str(err))
            return 1

    print_error("Unknown command")
    return 1


if __name__ == "__main__":
    raise SystemExit(run_cli())

import argparse
import os

from rich.console import Console

from models.project import Project
from models.task import Task
from models.user import User
from utils.storage import DEFAULT_DATA_FILE as DEFAULT_DATA_FILE_PATH, load_data, save_data

DEFAULT_DATA_FILE = DEFAULT_DATA_FILE_PATH

console = Console()


def load_store(file_path=None):
    path = file_path if file_path is not None else DEFAULT_DATA_FILE
    data = load_data(path)
    users = [User.from_dict(item) for item in data.get("users", [])]
    projects = [Project.from_dict(item) for item in data.get("projects", [])]
    tasks = [Task.from_dict(item) for item in data.get("tasks", [])]
    return {"users": users, "projects": projects, "tasks": tasks}


def save_store(store, file_path=None):
    path = file_path if file_path is not None else DEFAULT_DATA_FILE
    os.makedirs(os.path.dirname(path), exist_ok=True) if os.path.dirname(path) else None
    data = {
        "users": [item.to_dict() for item in store["users"]],
        "projects": [item.to_dict() for item in store["projects"]],
        "tasks": [item.to_dict() for item in store["tasks"]],
    }
    save_data(data, path)


def find_user(store, name):
    for user in store["users"]:
        if user.name.lower() == name.lower():
            return user
    return None


def find_project(store, title):
    for project in store["projects"]:
        if project.title.lower() == title.lower():
            return project
    return None


def build_parser():
    parser = argparse.ArgumentParser(description="Project Management CLI")
    subparsers = parser.add_subparsers(dest="command")

    add_user = subparsers.add_parser("add-user", help="Add a user")
    add_user.add_argument("--name", required=True)
    add_user.add_argument("--email", default="")

    add_project = subparsers.add_parser("add-project", help="Add a project")
    add_project.add_argument("--user", required=True)
    add_project.add_argument("--title", required=True)
    add_project.add_argument("--description", default="")
    add_project.add_argument("--due-date", default="")

    add_task = subparsers.add_parser("add-task", help="Add a task")
    add_task.add_argument("--project", required=True)
    add_task.add_argument("--title", required=True)
    add_task.add_argument("--assigned-to", default="")

    list_projects = subparsers.add_parser("list-projects", help="List projects for a user")
    list_projects.add_argument("--user", required=True)

    list_tasks = subparsers.add_parser("list-tasks", help="List tasks for a project")
    list_tasks.add_argument("--project", required=True)

    complete_task = subparsers.add_parser("complete-task", help="Mark a task complete")
    complete_task.add_argument("--project", required=True)
    complete_task.add_argument("--title", required=True)

    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)

    store = load_store()

    if args.command == "add-user":
        if find_user(store, args.name):
            console.print("[red]User already exists.[/red]")
            return
        user = User(name=args.name, email=args.email)
        store["users"].append(user)
        save_store(store)
        console.print(f"Added user: {user}")
        return

    if args.command == "add-project":
        user = find_user(store, args.user)
        if not user:
            console.print("[red]User not found.[/red]")
            return
        project = Project(args.title, args.description, user.id, args.due_date)
        store["projects"].append(project)
        save_store(store)
        console.print(f"Added project: {project}")
        return

    if args.command == "add-task":
        project = find_project(store, args.project)
        if not project:
            console.print("[red]Project not found.[/red]")
            return
        assigned_to = project.user_id
        if args.assigned_to:
            user = find_user(store, args.assigned_to)
            assigned_to = user.id if user else args.assigned_to
        task = Task(args.title, project.id, assigned_to)
        store["tasks"].append(task)
        save_store(store)
        console.print(f"Added task: {task}")
        return

    if args.command == "list-projects":
        user = find_user(store, args.user)
        if not user:
            console.print("[red]User not found.[/red]")
            return
        projects = [project for project in store["projects"] if project.user_id == user.id]
        if not projects:
            console.print("No projects found.")
            return
        for project in projects:
            console.print(project)
        return

    if args.command == "list-tasks":
        project = find_project(store, args.project)
        if not project:
            console.print("[red]Project not found.[/red]")
            return
        tasks = [task for task in store["tasks"] if task.project_id == project.id]
        if not tasks:
            console.print("No tasks found.")
            return
        for task in tasks:
            console.print(task)
        return

    if args.command == "complete-task":
        project = find_project(store, args.project)
        if not project:
            console.print("[red]Project not found.[/red]")
            return
        for task in store["tasks"]:
            if task.project_id == project.id and task.title.lower() == args.title.lower():
                task.mark_complete()
                save_store(store)
                console.print(f"Completed task: {task}")
                return
        console.print("[red]Task not found.[/red]")
        return

    parser.print_help()

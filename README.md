# Python Project Management CLI

A simple command-line tool for managing users, projects, and tasks with JSON persistence.

## Features
- Add and list users
- Add projects for a user
- Add tasks to a project
- Mark tasks as completed
- Persist data to JSON files

## Setup
1. python -m venv .venv
2. source .venv/bin/activate
3. pip install -r requirements.txt

## Usage
- python main.py add-user --name "Alex" --email "alex@example.com"
- python main.py add-project --user "Alex" --title "CLI Tool" --description "Build CLI" --due-date 2026-06-20
- python main.py add-task --project "CLI Tool" --title "Implement add-task" --assigned-to "Alex"
- python main.py list-projects --user "Alex"
- python main.py list-tasks --project "CLI Tool"
- python main.py complete-task --project "CLI Tool" --title "Implement add-task"

## Notes
- Data is stored in data/project_data.json.
- The project uses the standard library and the `rich` package for nicer output.

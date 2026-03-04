# Mini Project Tracker CLI

I made this small Python CLI app to practice OOP, file handling, and argparse.
It lets me manage users, projects, and tasks from the terminal.

## What it can do

- Add and list users
- Add projects under a user
- List projects (all users or just one user)
- Search projects with a keyword
- Add tasks inside a project
- List project tasks
- Mark tasks as complete
- Update task status manually
- Save/load data using local JSON (`data/database.json`)

## Project Structure

```text
CLI-TOOL/
  main.py
  models/
    person.py
    user.py
    project.py
    task.py
  storage/
    json_storage.py
  utils/
    helpers.py
  data/
    database.json
  tests/
    test_models.py
    test_storage.py
    test_cli.py
  requirements.txt
```

## Setup

1. Open terminal in `CLI-TOOL`
2. (Optional) create a virtual environment
3. Install dependencies

```bash
pip install -r requirements.txt
```

## Example commands

```bash
python main.py add-user --name "Alex" --email "alex@mail.com"
python main.py list-users

python main.py add-project --user "Alex" --title "CLI Tool" --description "School lab" --due-date "2026-03-20"
python main.py list-projects
python main.py list-projects --user "Alex"
python main.py search-projects --keyword "cli"

python main.py add-task --project "CLI Tool" --title "Implement add-task" --assigned-to "Alex" --contributors "Sam" "Mia"
python main.py list-tasks --project "CLI Tool"
python main.py complete-task --project "CLI Tool" --title "Implement add-task"
python main.py update-task --project "CLI Tool" --title "Implement add-task" --status "In Progress"
```

## Run tests

Run all tests:

```bash
pytest -q
```

## Known limits (for now)

- Due date is stored as plain text (no strict date validation yet)
- There are no delete commands yet
- Different users can still have projects with the same title

## Notes

This project is intentionally simple and beginner-friendly.
The main focus was understanding classes, relationships between models,
and saving/loading nested data in JSON.

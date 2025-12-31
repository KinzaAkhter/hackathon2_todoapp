# Quickstart Guide: In-Memory CLI Todo Application

**Date**: 2025-12-31  
**Feature**: 001-todo

## Getting Started

1. Ensure you have Python 3.13+ installed on your system
2. Install UV package manager if not already installed
3. Clone or download the project repository
4. Navigate to the project root directory
5. Run the application using the command: `uv run src/evolution_todo/main.py`

## Available Commands

Once the application is running, you can use the following commands:

- `add "title" [description]` - Add a new task with the given title and optional description
- `list` - Display all tasks with their ID, title, description, and completion status
- `update <id> [new_title] [new_description]` - Update the task with the given ID
- `delete <id>` - Delete the task with the given ID
- `complete <id>` - Mark the task with the given ID as complete
- `incomplete <id>` - Mark the task with the given ID as incomplete
- `help` - Display available commands
- `quit` or `exit` - Exit the application

## Example Usage

```
Welcome to the In-Memory CLI Todo Application!

> add "Buy groceries" "Milk, eggs, bread"
Task added successfully with ID: 1

> add "Finish report" 
Task added successfully with ID: 2

> list
ID  | Title         | Description      | Status
----|---------------|------------------|--------
1   | Buy groceries | Milk, eggs, bread| [ ] Incomplete
2   | Finish report | (no description) | [ ] Incomplete

> complete 1
Task 1 marked as complete

> list
ID  | Title         | Description      | Status
----|---------------|------------------|--------
1   | Buy groceries | Milk, eggs, bread| [x] Complete
2   | Finish report | (no description) | [ ] Incomplete

> quit
Goodbye!
```

## Running Tests

To run the unit tests for this application:
1. Navigate to the project root directory
2. Run the command: `uv run pytest tests/test_todo.py`

This will execute all the unit tests and show the results, including code coverage information.
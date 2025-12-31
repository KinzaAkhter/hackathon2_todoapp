"""
Main entry point for the In-Memory CLI Todo Application.
"""
import re
from typing import Optional
from .todo_manager import TodoManager


def parse_command(user_input: str) -> tuple:
    """
    Parses the user command and extracts the command name and arguments.
    
    Args:
        user_input: The raw user input string
        
    Returns:
        A tuple containing the command name and a list of arguments
    """
    user_input = user_input.strip()
    if not user_input:
        return "help", []
    
    parts = user_input.split(maxsplit=1)
    command = parts[0].lower()
    
    if len(parts) > 1:
        args = parts[1].strip()
        # Extract quoted strings for titles/descriptions with spaces
        quoted_args = re.findall(r'"([^"]*)"', args)
        if quoted_args:
            return command, quoted_args
        else:
            return command, [args]
    else:
        return command, []


def add_task_cli(manager: TodoManager, args: list) -> str:
    """
    Handles the 'add' command.
    
    Args:
        manager: The TodoManager instance
        args: List of arguments from the command
        
    Returns:
        A string response message
    """
    if not args or not args[0].strip():
        return "Error: Title is required. Usage: add \"title\" [description]"
    
    title = args[0].strip()
    description = args[1].strip() if len(args) > 1 else ""
    
    try:
        task = manager.add_task(title, description)
        return f"Task added successfully with ID: {task.id}"
    except ValueError as e:
        return f"Error: {str(e)}"


def list_tasks_cli(manager: TodoManager, args: list) -> str:
    """
    Handles the 'list' command.
    
    Args:
        manager: The TodoManager instance
        args: List of arguments from the command
        
    Returns:
        A string response message
    """
    tasks = manager.list_tasks()
    
    if not tasks:
        return "No tasks found."
    
    # Create a formatted table
    result = "ID  | Title              | Description              | Status\n"
    result += "----|--------------------|--------------------------|--------\n"
    
    for task in tasks:
        status = "[x] Complete" if task.completed else "[ ] Incomplete"
        description = task.description if task.description else "(no description)"
        
        # Truncate long titles and descriptions for display
        title_display = task.title[:18]
        desc_display = description[:24]
        
        result += f"{task.id:<3} | {title_display:<18} | {desc_display:<24} | {status}\n"
    
    return result


def update_task_cli(manager: TodoManager, args: list) -> str:
    """
    Handles the 'update' command.
    
    Args:
        manager: The TodoManager instance
        args: List of arguments from the command
        
    Returns:
        A string response message
    """
    if len(args) < 2:
        return "Error: ID and at least one field to update are required. Usage: update <id> [new_title] [new_description]"
    
    try:
        task_id = int(args[0])
    except ValueError:
        return "Error: Task ID must be a number."
    
    # Determine which fields to update
    new_title = args[1] if len(args) > 1 and args[1] else None
    new_description = args[2] if len(args) > 2 and args[2] else None
    
    updated_task = manager.update_task(task_id, new_title, new_description)
    
    if updated_task:
        return f"Task {task_id} updated successfully"
    else:
        return f"Error: Task with ID {task_id} not found."


def delete_task_cli(manager: TodoManager, args: list) -> str:
    """
    Handles the 'delete' command.
    
    Args:
        manager: The TodoManager instance
        args: List of arguments from the command
        
    Returns:
        A string response message
    """
    if not args:
        return "Error: Task ID is required. Usage: delete <id>"
    
    try:
        task_id = int(args[0])
    except ValueError:
        return "Error: Task ID must be a number."
    
    if manager.delete_task(task_id):
        return f"Task {task_id} deleted successfully"
    else:
        return f"Error: Task with ID {task_id} not found."


def complete_task_cli(manager: TodoManager, args: list) -> str:
    """
    Handles the 'complete' command.
    
    Args:
        manager: The TodoManager instance
        args: List of arguments from the command
        
    Returns:
        A string response message
    """
    if not args:
        return "Error: Task ID is required. Usage: complete <id>"
    
    try:
        task_id = int(args[0])
    except ValueError:
        return "Error: Task ID must be a number."
    
    if manager.mark_complete(task_id):
        return f"Task {task_id} marked as complete"
    else:
        return f"Error: Task with ID {task_id} not found."


def incomplete_task_cli(manager: TodoManager, args: list) -> str:
    """
    Handles the 'incomplete' command.
    
    Args:
        manager: The TodoManager instance
        args: List of arguments from the command
        
    Returns:
        A string response message
    """
    if not args:
        return "Error: Task ID is required. Usage: incomplete <id>"
    
    try:
        task_id = int(args[0])
    except ValueError:
        return "Error: Task ID must be a number."
    
    if manager.mark_incomplete(task_id):
        return f"Task {task_id} marked as incomplete"
    else:
        return f"Error: Task with ID {task_id} not found."


def help_command(args: list) -> str:
    """
    Handles the 'help' command.
    
    Args:
        args: List of arguments from the command
        
    Returns:
        A string response message
    """
    help_text = """
Available commands:
- add "title" [description] - Add a new task with the given title and optional description
- list - Display all tasks with their ID, title, description, and completion status
- update <id> [new_title] [new_description] - Update the task with the given ID
- delete <id> - Delete the task with the given ID
- complete <id> - Mark the task with the given ID as complete
- incomplete <id> - Mark the task with the given ID as incomplete
- help - Display available commands
- quit or exit - Exit the application
"""
    return help_text


def main():
    """
    Main application loop that continuously prompts for user input.
    """
    print("Welcome to the In-Memory CLI Todo Application!")
    manager = TodoManager()
    
    while True:
        try:
            user_input = input("\n> ").strip()
            command, args = parse_command(user_input)
            
            # Handle quit/exit commands
            if command in ["quit", "exit"]:
                print("Goodbye!")
                break
            
            # Handle different commands
            if command == "add":
                response = add_task_cli(manager, args)
            elif command == "list":
                response = list_tasks_cli(manager, args)
            elif command == "update":
                response = update_task_cli(manager, args)
            elif command == "delete":
                response = delete_task_cli(manager, args)
            elif command == "complete":
                response = complete_task_cli(manager, args)
            elif command == "incomplete":
                response = incomplete_task_cli(manager, args)
            elif command == "help":
                response = help_command(args)
            else:
                response = f"Unknown command: {command}. Type 'help' for available commands."
            
            print(response)
            
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except EOFError:
            print("\nGoodbye!")
            break


if __name__ == "__main__":
    main()
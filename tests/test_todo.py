"""
Unit tests for the In-Memory CLI Todo Application.
Tests for adding tasks with title and optional description.
"""
import pytest
from src.evolution_todo.models import Task
from src.evolution_todo.todo_manager import TodoManager


def test_add_task_with_title_only():
    """Test adding a task with only a title."""
    manager = TodoManager()
    task = manager.add_task("Buy groceries")
    
    assert task.id == 1
    assert task.title == "Buy groceries"
    assert task.description == ""
    assert task.completed is False
    assert len(manager.tasks) == 1


def test_add_task_with_title_and_description():
    """Test adding a task with both title and description."""
    manager = TodoManager()
    task = manager.add_task("Finish report", "Complete the quarterly report")
    
    assert task.id == 1
    assert task.title == "Finish report"
    assert task.description == "Complete the quarterly report"
    assert task.completed is False
    assert len(manager.tasks) == 1


def test_add_multiple_tasks():
    """Test adding multiple tasks with auto-incrementing IDs."""
    manager = TodoManager()
    task1 = manager.add_task("First task")
    task2 = manager.add_task("Second task", "With description")

    assert task1.id == 1
    assert task2.id == 2
    assert len(manager.tasks) == 2


def test_add_task_without_title():
    """Test that adding a task without a title raises ValueError."""
    manager = TodoManager()

    with pytest.raises(ValueError, match="Task title cannot be empty"):
        manager.add_task("")

    with pytest.raises(ValueError, match="Task title cannot be empty"):
        manager.add_task("   ")  # Only whitespace

    with pytest.raises(ValueError, match="Task title cannot be empty"):
        manager.add_task(None)


def test_list_tasks_empty():
    """Test listing tasks when no tasks exist."""
    manager = TodoManager()
    tasks = manager.list_tasks()

    assert tasks == []
    assert len(tasks) == 0


def test_list_tasks_with_items():
    """Test listing tasks when tasks exist."""
    manager = TodoManager()
    manager.add_task("First task")
    manager.add_task("Second task", "With description")

    tasks = manager.list_tasks()

    assert len(tasks) == 2
    assert tasks[0].title == "First task"
    assert tasks[1].title == "Second task"
    assert tasks[1].description == "With description"


def test_update_task_title():
    """Test updating a task's title."""
    manager = TodoManager()
    original_task = manager.add_task("Original title", "Original description")

    updated_task = manager.update_task(original_task.id, "New title")

    assert updated_task is not None
    assert updated_task.id == original_task.id
    assert updated_task.title == "New title"
    assert updated_task.description == "Original description"


def test_update_task_description():
    """Test updating a task's description."""
    manager = TodoManager()
    original_task = manager.add_task("Original title", "Original description")

    updated_task = manager.update_task(original_task.id, new_description="New description")

    assert updated_task is not None
    assert updated_task.id == original_task.id
    assert updated_task.title == "Original title"
    assert updated_task.description == "New description"


def test_update_task_both_fields():
    """Test updating both title and description of a task."""
    manager = TodoManager()
    original_task = manager.add_task("Original title", "Original description")

    updated_task = manager.update_task(original_task.id, "New title", "New description")

    assert updated_task is not None
    assert updated_task.id == original_task.id
    assert updated_task.title == "New title"
    assert updated_task.description == "New description"


def test_update_task_invalid_id():
    """Test updating a task with an invalid ID."""
    manager = TodoManager()
    manager.add_task("Original title", "Original description")

    # Try to update a task with an ID that doesn't exist
    result = manager.update_task(999, "New title")

    assert result is None


def test_delete_task():
    """Test deleting a task by ID."""
    manager = TodoManager()
    task_to_delete = manager.add_task("Task to delete", "Description")
    manager.add_task("Another task", "Another description")

    # Verify both tasks exist initially
    assert len(manager.tasks) == 2

    # Delete the first task
    result = manager.delete_task(task_to_delete.id)

    # Verify the result and that only one task remains
    assert result is True
    assert len(manager.tasks) == 1

    # Verify the remaining task is the correct one
    remaining_task = manager.tasks[0]
    assert remaining_task.title == "Another task"
    assert remaining_task.description == "Another description"


def test_delete_nonexistent_task():
    """Test deleting a task with an ID that doesn't exist."""
    manager = TodoManager()
    manager.add_task("Existing task", "Description")

    # Try to delete a task with an ID that doesn't exist
    result = manager.delete_task(999)

    # Verify the result and that the existing task remains
    assert result is False
    assert len(manager.tasks) == 1
    assert manager.tasks[0].title == "Existing task"


def test_mark_task_complete():
    """Test marking a task as complete."""
    manager = TodoManager()
    task = manager.add_task("Task to complete", "Description")

    # Verify the task is initially incomplete
    assert task.completed is False

    # Mark the task as complete
    result = manager.mark_complete(task.id)

    # Verify the result and that the task is now complete
    assert result is True
    assert task.completed is True


def test_mark_task_incomplete():
    """Test marking a task as incomplete."""
    manager = TodoManager()
    task = manager.add_task("Task to mark incomplete", "Description")

    # First mark the task as complete
    manager.mark_complete(task.id)
    assert task.completed is True

    # Now mark it as incomplete
    result = manager.mark_incomplete(task.id)

    # Verify the result and that the task is now incomplete
    assert result is True
    assert task.completed is False


def test_mark_nonexistent_task():
    """Test marking a task with an ID that doesn't exist."""
    manager = TodoManager()
    manager.add_task("Existing task", "Description")

    # Try to mark a task with an ID that doesn't exist as complete
    result_complete = manager.mark_complete(999)
    result_incomplete = manager.mark_incomplete(999)

    # Verify the results
    assert result_complete is False
    assert result_incomplete is False
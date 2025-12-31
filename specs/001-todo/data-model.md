# Data Model: In-Memory CLI Todo Application

**Date**: 2025-12-31  
**Feature**: 001-todo

## Task Entity

### Attributes
- **id** (int): Auto-incrementing unique identifier for the task, starting from 1
- **title** (str): Required title of the task (non-empty string)
- **description** (str): Optional description of the task (can be empty, defaults to empty string)
- **completed** (bool): Status indicating whether the task is complete (default: False)

### Validation Rules
- Title must be a non-empty string
- ID must be a positive integer
- Completed status must be a boolean value

### State Transitions
- A task starts with `completed=False`
- A task can transition from `completed=False` to `completed=True` (when marked complete)
- A task can transition from `completed=True` to `completed=False` (when marked incomplete)

## TodoManager Data Structure

### Internal Storage
- **tasks** (list): A list of Task objects, maintained in memory
- **next_id** (int): An integer counter for auto-incrementing IDs, starting at 1

### Operations
- **Add**: Appends a new Task object to the tasks list and increments next_id
- **List**: Returns all Task objects in the tasks list
- **Update**: Finds a Task by ID and modifies its title or description
- **Delete**: Removes a Task from the tasks list by ID
- **Mark Complete/Incomplete**: Finds a Task by ID and changes its completed status

## Relationships
- No relationships between entities are required for this application
- Each Task is independent and identified by its unique ID
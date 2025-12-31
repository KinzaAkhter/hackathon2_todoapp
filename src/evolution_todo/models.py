"""
Task data model for the In-Memory CLI Todo Application.
"""
from dataclasses import dataclass
from typing import Optional


@dataclass
class Task:
    """
    Represents a task in the todo application.
    
    Attributes:
        id: Auto-incrementing unique identifier for the task, starting from 1
        title: Required title of the task (non-empty string)
        description: Optional description of the task (can be empty, defaults to empty string)
        completed: Status indicating whether the task is complete (default: False)
    """
    id: int
    title: str
    description: Optional[str] = ""
    completed: bool = False

    def __post_init__(self):
        """
        Validates the task after initialization.
        
        Raises:
            ValueError: If title is empty or None
        """
        if not self.title or not self.title.strip():
            raise ValueError("Task title cannot be empty")
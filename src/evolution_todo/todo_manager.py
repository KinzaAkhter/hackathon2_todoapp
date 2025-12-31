"""
TodoManager for the In-Memory CLI Todo Application.
Handles all business logic for task operations.
"""
from typing import List, Optional
from .models import Task


class TodoManager:
    """
    Manages the collection of tasks in memory.
    
    Attributes:
        tasks: A list of Task objects, maintained in memory
        next_id: An integer counter for auto-incrementing IDs, starting at 1
    """
    
    def __init__(self):
        """
        Initializes the TodoManager with an empty task list and ID counter.
        """
        self.tasks: List[Task] = []
        self.next_id: int = 1
    
    def add_task(self, title: str, description: Optional[str] = "") -> Task:
        """
        Adds a new task to the task list.
        
        Args:
            title: The required title of the task
            description: The optional description of the task
            
        Returns:
            The newly created Task object
            
        Raises:
            ValueError: If title is empty
        """
        task = Task(id=self.next_id, title=title, description=description, completed=False)
        self.tasks.append(task)
        self.next_id += 1
        return task
    
    def list_tasks(self) -> List[Task]:
        """
        Returns all tasks in the task list.
        
        Returns:
            A list of all Task objects
        """
        return self.tasks
    
    def update_task(self, task_id: int, new_title: Optional[str] = None, 
                   new_description: Optional[str] = None) -> Optional[Task]:
        """
        Updates an existing task's title or description.
        
        Args:
            task_id: The ID of the task to update
            new_title: The new title (optional)
            new_description: The new description (optional)
            
        Returns:
            The updated Task object if found, None otherwise
        """
        task = self.get_task_by_id(task_id)
        if task:
            if new_title is not None:
                task.title = new_title
            if new_description is not None:
                task.description = new_description
            return task
        return None
    
    def delete_task(self, task_id: int) -> bool:
        """
        Deletes a task by ID.
        
        Args:
            task_id: The ID of the task to delete
            
        Returns:
            True if the task was deleted, False if not found
        """
        task = self.get_task_by_id(task_id)
        if task:
            self.tasks.remove(task)
            return True
        return False
    
    def mark_complete(self, task_id: int) -> bool:
        """
        Marks a task as complete.
        
        Args:
            task_id: The ID of the task to mark complete
            
        Returns:
            True if the task was marked complete, False if not found
        """
        task = self.get_task_by_id(task_id)
        if task:
            task.completed = True
            return True
        return False
    
    def mark_incomplete(self, task_id: int) -> bool:
        """
        Marks a task as incomplete.
        
        Args:
            task_id: The ID of the task to mark incomplete
            
        Returns:
            True if the task was marked incomplete, False if not found
        """
        task = self.get_task_by_id(task_id)
        if task:
            task.completed = False
            return True
        return False
    
    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Retrieves a task by its ID.
        
        Args:
            task_id: The ID of the task to retrieve
            
        Returns:
            The Task object if found, None otherwise
        """
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None
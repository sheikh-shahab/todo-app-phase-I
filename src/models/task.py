"""
Task model for the console-based Todo application.

This module defines the Task data structure with validation rules
as specified in the feature requirements.
"""
from dataclasses import dataclass
from typing import Optional


@dataclass
class Task:
    """
    Represents a task in the todo application.
    
    Attributes:
        id: Unique identifier for the task
        title: Brief description of the task (required, non-empty)
        description: Detailed information about the task (optional)
        completed: Completion status of the task (default: False)
    """
    id: int
    title: str
    description: Optional[str] = None
    completed: bool = False

    def __post_init__(self):
        """
        Validate the task attributes after initialization.
        
        Raises:
            ValueError: If title is empty or contains only whitespace
        """
        if not self.title or self.title.isspace():
            raise ValueError("Task title cannot be empty or contain only whitespace")
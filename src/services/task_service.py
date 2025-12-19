"""
Task service for the console-based Todo application.

This module provides the business logic for managing tasks,
including adding, updating, and retrieving tasks.
"""
from typing import Dict, List, Optional
from src.models.task import Task


class TaskService:
    """
    Service class for managing tasks in the todo application.

    Provides methods for creating, retrieving, updating, and deleting tasks.
    Uses in-memory storage as specified in the requirements.
    """

    def __init__(self):
        """
        Initialize the task service with empty storage and ID generator.
        """
        self.tasks: Dict[int, Task] = {}
        self._next_id = 1

    def add_task(self, title: str, description: Optional[str] = None) -> Dict:
        """
        Add a new task to the collection.

        Args:
            title: Required task title (non-empty, non-whitespace)
            description: Optional task description

        Returns:
            Dict with success status, task_id, and message
        """
        # Validate input
        if not title or title.isspace():
            return {
                "success": False,
                "message": "Task title cannot be empty or contain only whitespace"
            }

        # Create new task
        task_id = self._get_next_id()
        task = Task(
            id=task_id,
            title=title.strip(),
            description=description.strip() if description else None,
            completed=False
        )

        # Store the task
        self.tasks[task_id] = task

        return {
            "success": True,
            "task_id": task_id,
            "message": f"Task '{task.title}' added successfully with ID: {task_id}"
        }

    def get_all_tasks(self) -> List[Task]:
        """
        Retrieve all tasks from the task collection.

        Returns:
            List of all Task objects in the collection
        """
        return list(self.tasks.values())

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> Dict:
        """
        Update an existing task in the task collection.

        Args:
            task_id: ID of the task to update
            title: New title for the task (if provided)
            description: New description for the task (if provided)

        Returns:
            Dict with success status and message
        """
        if task_id not in self.tasks:
            return {
                "success": False,
                "message": f"Task with ID {task_id} does not exist."
            }

        task = self.tasks[task_id]

        # Update title if provided
        if title is not None:
            if not title or title.isspace():
                return {
                    "success": False,
                    "message": "Task title cannot be empty or contain only whitespace"
                }
            task.title = title.strip()

        # Update description if provided
        if description is not None:
            task.description = description.strip() if description else None

        return {
            "success": True,
            "message": f"Task {task_id} updated successfully."
        }

    def delete_task(self, task_id: int) -> Dict:
        """
        Delete an existing task from the task collection.

        Args:
            task_id: ID of the task to delete

        Returns:
            Dict with success status and message
        """
        if task_id not in self.tasks:
            return {
                "success": False,
                "message": f"Task with ID {task_id} does not exist."
            }

        removed_task = self.tasks.pop(task_id)

        return {
            "success": True,
            "message": f"Task '{removed_task.title}' deleted successfully."
        }

    def complete_task(self, task_id: int) -> Dict:
        """
        Mark an existing task as complete in the task collection.

        Args:
            task_id: ID of the task to mark as complete

        Returns:
            Dict with success status and message
        """
        if task_id not in self.tasks:
            return {
                "success": False,
                "message": f"Task with ID {task_id} does not exist."
            }

        self.tasks[task_id].completed = True

        return {
            "success": True,
            "message": f"Task {task_id} marked as complete."
        }

    def incomplete_task(self, task_id: int) -> Dict:
        """
        Mark an existing task as incomplete in the task collection.

        Args:
            task_id: ID of the task to mark as incomplete

        Returns:
            Dict with success status and message
        """
        if task_id not in self.tasks:
            return {
                "success": False,
                "message": f"Task with ID {task_id} does not exist."
            }

        self.tasks[task_id].completed = False

        return {
            "success": True,
            "message": f"Task {task_id} marked as incomplete."
        }

    def _get_next_id(self) -> int:
        """
        Get the next available task ID that doesn't conflict with existing tasks.

        Returns:
            Next available unique ID for a task
        """
        while self._next_id in self.tasks:
            self._next_id += 1
        return self._next_id
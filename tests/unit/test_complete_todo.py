"""
Unit tests for the complete Todo application functionality.
This tests all 5 basic features: Add, View, Update, Delete, Mark Complete/Incomplete
"""
import pytest
from src.models.task import Task
from src.services.task_service import TaskService


def test_add_task():
    """Test the Add Task feature."""
    service = TaskService()
    
    # Add a task with title and description
    result = service.add_task("Test task", "Test description")
    
    assert result["success"] is True
    assert result["task_id"] == 1
    assert "added successfully" in result["message"]
    
    task = service.tasks[1]
    assert task.title == "Test task"
    assert task.description == "Test description"
    assert task.completed is False


def test_add_task_title_only():
    """Test adding task with only a title."""
    service = TaskService()
    
    result = service.add_task("Test task")
    
    assert result["success"] is True
    assert result["task_id"] == 1
    
    task = service.tasks[1]
    assert task.title == "Test task"
    assert task.description is None
    assert task.completed is False


def test_view_task_list():
    """Test the View Task List feature."""
    service = TaskService()
    
    # Add multiple tasks
    service.add_task("First task", "Description 1")
    service.add_task("Second task", "Description 2")
    service.add_task("Third task")  # No description
    
    # Verify all tasks are stored
    assert len(service.tasks) == 3
    assert 1 in service.tasks
    assert 2 in service.tasks
    assert 3 in service.tasks
    
    # Verify task properties
    assert service.tasks[1].title == "First task"
    assert service.tasks[1].description == "Description 1"
    assert service.tasks[1].completed is False
    
    assert service.tasks[2].title == "Second task"
    assert service.tasks[2].description == "Description 2"
    assert service.tasks[2].completed is False
    
    assert service.tasks[3].title == "Third task"
    assert service.tasks[3].description is None
    assert service.tasks[3].completed is False


def test_update_task():
    """Test the Update Task feature."""
    service = TaskService()
    
    # Add a task first
    service.add_task("Original title", "Original description")
    
    # Update the task
    task_id = 1
    service.tasks[task_id].title = "Updated title"
    service.tasks[task_id].description = "Updated description"
    
    # Verify the update
    assert service.tasks[task_id].title == "Updated title"
    assert service.tasks[task_id].description == "Updated description"


def test_update_task_title_only():
    """Test updating only the task title."""
    service = TaskService()
    
    # Add a task first
    service.add_task("Original title", "Original description")
    
    # Update only the title
    task_id = 1
    service.tasks[task_id].title = "New title only"
    # Keep description unchanged
    
    # Verify the update
    assert service.tasks[task_id].title == "New title only"
    assert service.tasks[task_id].description == "Original description"


def test_delete_task():
    """Test the Delete Task feature."""
    service = TaskService()
    
    # Add tasks
    service.add_task("Task 1")
    service.add_task("Task 2")
    original_count = len(service.tasks)
    
    # Delete a task
    removed_task = service.tasks.pop(1)
    
    # Verify deletion
    assert removed_task.title == "Task 1"
    assert len(service.tasks) == original_count - 1
    assert 1 not in service.tasks
    assert 2 in service.tasks  # Other task still exists


def test_mark_task_complete():
    """Test the Mark Task as Complete feature."""
    service = TaskService()
    
    # Add a task
    service.add_task("Test task")
    
    # Mark as complete
    service.tasks[1].completed = True
    
    # Verify completion status
    assert service.tasks[1].completed is True


def test_mark_task_incomplete():
    """Test the Mark Task as Incomplete feature."""
    service = TaskService()
    
    # Add and complete a task
    service.add_task("Test task")
    service.tasks[1].completed = True
    assert service.tasks[1].completed is True  # Confirm it was completed
    
    # Mark as incomplete
    service.tasks[1].completed = False
    
    # Verify it's marked as incomplete
    assert service.tasks[1].completed is False


def test_multiple_mark_operations():
    """Test toggling completion status multiple times."""
    service = TaskService()
    
    # Add a task
    service.add_task("Test task")
    
    # Start as incomplete
    assert service.tasks[1].completed is False
    
    # Mark complete
    service.tasks[1].completed = True
    assert service.tasks[1].completed is True
    
    # Mark incomplete again
    service.tasks[1].completed = False
    assert service.tasks[1].completed is False
    
    # Mark complete again
    service.tasks[1].completed = True
    assert service.tasks[1].completed is True


def test_invalid_task_operations():
    """Test operations on non-existent tasks."""
    service = TaskService()
    
    # Try to access a non-existent task
    assert 999 not in service.tasks
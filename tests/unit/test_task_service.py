"""
Unit tests for the TaskService class in the console-based Todo application.

This module provides comprehensive unit tests for all TaskService methods,
ensuring proper functionality of adding, listing, updating, deleting, and
managing task completion status.
"""
import pytest
from src.models.task import Task
from src.services.task_service import TaskService


class TestTaskService:
    """
    Test class for TaskService methods.
    """

    def test_add_task_success(self):
        """Test successful task addition."""
        service = TaskService()

        result = service.add_task("Test task", "A test description")

        assert result["success"] == True
        assert "task_id" in result
        assert result["task_id"] == 1
        assert "added successfully" in result["message"]

        # Verify task is stored
        task = service.tasks[result["task_id"]]
        assert task.title == "Test task"
        assert task.description == "A test description"
        assert task.completed == False

    def test_add_task_title_only(self):
        """Test adding task with only a title."""
        service = TaskService()

        result = service.add_task("Test task")

        assert result["success"] == True
        assert "task_id" in result
        assert result["task_id"] == 1

        # Verify task is stored
        task = service.tasks[result["task_id"]]
        assert task.title == "Test task"
        assert task.description is None
        assert task.completed == False

    def test_add_task_invalid_title(self):
        """Test adding task with invalid title."""
        service = TaskService()

        # Test empty title
        result = service.add_task("")
        assert result["success"] == False
        assert "cannot be empty" in result["message"]

        # Test whitespace-only title
        result = service.add_task("   ")
        assert result["success"] == False
        assert "contain only whitespace" in result["message"]

    def test_unique_id_generation(self):
        """Test that IDs are unique."""
        service = TaskService()

        # Add multiple tasks
        result1 = service.add_task("Task 1")
        result2 = service.add_task("Task 2")
        result3 = service.add_task("Task 3")

        # Verify unique IDs
        assert result1["task_id"] == 1
        assert result2["task_id"] == 2
        assert result3["task_id"] == 3

    def test_get_all_tasks_empty(self):
        """Test getting all tasks when none exist."""
        service = TaskService()

        tasks = service.get_all_tasks()

        assert len(tasks) == 0

    def test_get_all_tasks_with_tasks(self):
        """Test getting all tasks when they exist."""
        service = TaskService()
        service.add_task("Task 1")
        service.add_task("Task 2")

        tasks = service.get_all_tasks()

        assert len(tasks) == 2
        titles = [task.title for task in tasks]
        assert "Task 1" in titles
        assert "Task 2" in titles

    def test_update_task_success(self):
        """Test successful task update."""
        service = TaskService()
        add_result = service.add_task("Original title", "Original description")
        task_id = add_result["task_id"]

        result = service.update_task(task_id, "New title", "New description")

        assert result["success"] == True
        assert result["message"] == f"Task {task_id} updated successfully."

        # Verify task was updated
        updated_task = service.tasks[task_id]
        assert updated_task.title == "New title"
        assert updated_task.description == "New description"

    def test_update_task_title_only(self):
        """Test updating only the task title."""
        service = TaskService()
        add_result = service.add_task("Original title", "Original description")
        task_id = add_result["task_id"]

        result = service.update_task(task_id, title="Updated title")

        assert result["success"] == True

        # Verify title was updated but description was not
        updated_task = service.tasks[task_id]
        assert updated_task.title == "Updated title"
        assert updated_task.description == "Original description"

    def test_update_task_description_only(self):
        """Test updating only the task description."""
        service = TaskService()
        add_result = service.add_task("Original title", "Original description")
        task_id = add_result["task_id"]

        result = service.update_task(task_id, description="Updated description")

        assert result["success"] == True

        # Verify description was updated but title was not
        updated_task = service.tasks[task_id]
        assert updated_task.title == "Original title"
        assert updated_task.description == "Updated description"

    def test_update_nonexistent_task(self):
        """Test updating a task that doesn't exist."""
        service = TaskService()

        result = service.update_task(999, "New title")

        assert result["success"] == False
        assert "does not exist" in result["message"]

    def test_update_task_with_invalid_title(self):
        """Test updating a task with an invalid title."""
        service = TaskService()
        add_result = service.add_task("Original title")
        task_id = add_result["task_id"]

        result = service.update_task(task_id, "  ")  # whitespace-only

        assert result["success"] == False
        assert "cannot be empty" in result["message"]

    def test_delete_task_success(self):
        """Test successful task deletion."""
        service = TaskService()
        add_result = service.add_task("Task to delete")
        task_id = add_result["task_id"]

        result = service.delete_task(task_id)

        assert result["success"] == True
        assert "deleted successfully" in result["message"]
        assert task_id not in service.tasks

    def test_delete_nonexistent_task(self):
        """Test deleting a task that doesn't exist."""
        service = TaskService()

        result = service.delete_task(999)

        assert result["success"] == False
        assert "does not exist" in result["message"]

    def test_complete_task_success(self):
        """Test successful task completion."""
        service = TaskService()
        add_result = service.add_task("Task to complete")
        task_id = add_result["task_id"]

        # Verify task starts as incomplete
        assert service.tasks[task_id].completed == False

        result = service.complete_task(task_id)

        assert result["success"] == True
        assert result["message"] == f"Task {task_id} marked as complete."
        assert service.tasks[task_id].completed == True

    def test_complete_nonexistent_task(self):
        """Test completing a task that doesn't exist."""
        service = TaskService()

        result = service.complete_task(999)

        assert result["success"] == False
        assert "does not exist" in result["message"]

    def test_incomplete_task_success(self):
        """Test successful task incompletion."""
        service = TaskService()
        add_result = service.add_task("Task to mark incomplete")
        task_id = add_result["task_id"]

        # Mark as complete first
        service.complete_task(task_id)
        assert service.tasks[task_id].completed == True

        result = service.incomplete_task(task_id)

        assert result["success"] == True
        assert result["message"] == f"Task {task_id} marked as incomplete."
        assert service.tasks[task_id].completed == False

    def test_incomplete_nonexistent_task(self):
        """Test marking a nonexistent task as incomplete."""
        service = TaskService()

        result = service.incomplete_task(999)

        assert result["success"] == False
        assert "does not exist" in result["message"]
# Quickstart: Add Task Feature

**Feature**: Add Task (001-add-task)  
**Date**: 2025-12-18  
**Status**: Draft

## Overview

This quickstart guide provides instructions for implementing and testing the Add Task feature in the console-based Todo application. It covers the essential components, setup process, and testing procedures.

## Architecture Overview

The Add Task feature follows a Model-Service-Interface architecture:

- **Model**: `src/models/task.py` - Defines the Task data structure
- **Service**: `src/services/task_service.py` - Contains business logic for task management
- **Interface**: `src/cli/main.py` - Handles console interactions

## Implementation Steps

### 1. Set up the Task Model

Create the Task model with the required attributes:

```python
# File: src/models/task.py
from dataclasses import dataclass
from typing import Optional

@dataclass
class Task:
    id: int
    title: str
    description: Optional[str] = None
    completed: bool = False
    
    def __post_init__(self):
        # Validate title upon creation
        if not self.title or self.title.isspace():
            raise ValueError("Task title cannot be empty or contain only whitespace")
```

### 2. Implement the Task Service

Create the service responsible for managing tasks:

```python
# File: src/services/task_service.py
from typing import Dict, Optional
from src.models.task import Task

class TaskService:
    def __init__(self):
        self.tasks: Dict[int, Task] = {}
        self._next_id = 1
    
    def add_task(self, title: str, description: Optional[str] = None) -> Dict:
        """
        Add a new task to the collection.
        
        Args:
            title: Task title (required, non-empty)
            description: Task description (optional)
            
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
    
    def _get_next_id(self) -> int:
        """Get the next available task ID."""
        while self._next_id in self.tasks:
            self._next_id += 1
        return self._next_id
```

### 3. Implement Console Interface

Create the interface to interact with the user:

```python
# File: src/cli/main.py
from src.services.task_service import TaskService

def main():
    """Main function to run the todo application."""
    service = TaskService()
    
    print("Console-based Todo Application")
    print("Commands: add, list, update, delete, complete, incomplete, quit")
    
    while True:
        command = input("\nEnter command: ").strip().lower()
        
        if command == "add":
            title = input("Enter task title: ")
            description = input("Enter task description (optional, press Enter to skip): ")
            description = description if description.strip() else None
            
            result = service.add_task(title, description)
            
            if result["success"]:
                print(f"✓ {result['message']}")
            else:
                print(f"✗ Error: {result['message']}")
                
        elif command == "quit":
            print("Goodbye!")
            break
        else:
            print("Unknown command. Available commands: add, list, update, delete, complete, incomplete, quit")

if __name__ == "__main__":
    main()
```

### 4. Add Input Validation Utilities

```python
# File: src/lib/validators.py
def validate_task_title(title: str) -> bool:
    """
    Validates that task title is not empty or whitespace-only.
    
    Args:
        title: The task title to validate
        
    Returns:
        True if valid, False otherwise
    """
    return bool(title) and not title.isspace()
```

## Testing the Feature

### Manual Testing

1. Run the application:
   ```bash
   python src/cli/main.py
   ```

2. Add a task with title only:
   - Command: `add`
   - Title: "Test task"
   - Description: (press Enter to skip)
   - Expected: Success message with assigned ID

3. Add a task with title and description:
   - Command: `add`
   - Title: "Test task with description"
   - Description: "This is a test description"
   - Expected: Success message with assigned ID

4. Test validation with empty title:
   - Command: `add`
   - Title: (press Enter or enter only spaces)
   - Expected: Error message

5. Verify unique ID generation:
   - Add multiple tasks
   - Confirm each has a unique, sequential ID

### Unit Testing

Create unit tests to verify the functionality:

```python
# File: tests/unit/test_task_service.py
import pytest
from src.models.task import Task
from src.services.task_service import TaskService


def test_add_task_success():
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


def test_add_task_title_only():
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


def test_add_task_invalid_title():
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
    

def test_unique_id_generation():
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
```

## Running the Application

To run the console application:

1. Ensure you have Python 3.13+ installed
2. Navigate to the project root directory
3. Run the application:

```bash
python src/cli/main.py
```

## Next Steps

After implementing the Add Task feature:

1. Implement View Task functionality to see the added tasks
2. Add Update Task functionality to modify existing tasks
3. Implement Delete Task functionality to remove tasks
4. Add Mark Complete/Incomplete functionality to update task status
5. Consider persistence implementation for cross-session data retention
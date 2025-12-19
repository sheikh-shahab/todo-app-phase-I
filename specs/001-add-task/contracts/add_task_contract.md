# Function Interface Contract: Add Task

**Feature**: Add Task (001-add-task)  
**Date**: 2025-12-18  
**Status**: Draft

## Overview

This contract defines the interface for adding tasks in the console-based Todo application. It specifies the function signature, input parameters, outputs, and error conditions.

## Primary Function: add_task

### Signature
```python
def add_task(title: str, description: str = None) -> dict:
    """
    Add a new task to the task collection.
    
    Args:
        title (str): Required task title (non-empty, non-whitespace)
        description (str, optional): Optional task description
    
    Returns:
        dict: Result dictionary with success status and task details
              {
                "success": bool,
                "task_id": int (if successful),
                "message": str (confirmation or error message)
              }
              
    Raises:
        ValueError: If title is empty or contains only whitespace
    """
```

### Parameters
- **title**: String containing the task title
  - Required: Yes
  - Type: str
  - Constraints: Must be non-empty and non-whitespace
  - Validation: Checked at function entry
  
- **description**: String containing the optional task description
  - Required: No
  - Type: str or None
  - Default: None
  - Constraints: None (can be empty)

### Return Value
The function returns a dictionary with the following keys:

- **success**: Boolean indicating if the operation was successful
  - True: Task was successfully added
  - False: Task was not added due to validation error

- **task_id**: Integer containing the unique ID assigned to the task
  - Present only when success is True
  - Auto-generated unique integer

- **message**: String containing either confirmation or error message
  - Confirmation message when task is successfully added
  - Error message when validation fails

### Example Usage

**Successful Addition:**
```python
result = add_task("Buy groceries")
print(result)
# Output: {"success": True, "task_id": 1, "message": "Task 'Buy groceries' added successfully with ID: 1"}
```

**With Description:**
```python
result = add_task("Complete project", "Finish the implementation by Friday")
print(result)
# Output: {"success": True, "task_id": 2, "message": "Task 'Complete project' added successfully with ID: 2"}
```

**Validation Error:**
```python
result = add_task("  ")  # Only whitespace
print(result)
# Output: {"success": False, "message": "Task title cannot be empty or contain only whitespace"}
```

### Error Conditions
1. **Invalid Title**: When title is empty or contains only whitespace characters
   - Returns: `{"success": False, "message": "Task title cannot be empty or contain only whitespace"}`
   - Raises: ValueError

### State Changes
- New Task object is created with unique ID
- Task is stored in the in-memory task collection
- Task status is set to incomplete (`completed=False`)

## Secondary Function: get_next_task_id

### Signature
```python
def get_next_task_id() -> int:
    """
    Generate the next unique task ID.
    
    Returns:
        int: Next available unique ID for a task
    """
```

### Purpose
This helper function manages the generation of unique task IDs, ensuring no conflicts with existing tasks.
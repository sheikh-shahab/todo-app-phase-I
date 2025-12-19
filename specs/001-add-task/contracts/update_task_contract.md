# Function Interface Contract: Update Task

**Feature**: Update Task (001-add-task)
**Date**: 2025-12-18
**Status**: Draft

## Overview

This contract defines the interface for updating tasks in the console-based Todo application. It specifies the function signature, input parameters, outputs, and error conditions.

## Primary Function: update_task

### Signature
```python
def update_task(task_id: int, title: str = None, description: str = None) -> dict:
    """
    Update an existing task in the task collection.

    Args:
        task_id (int): ID of the task to update
        title (str, optional): New title for the task (if provided)
        description (str, optional): New description for the task (if provided)

    Returns:
        dict: Result dictionary with success status and message
              {
                "success": bool,
                "message": str (confirmation or error message)
              }

    Raises:
        ValueError: If task_id does not exist in the collection
    """
```

### Parameters
- **task_id**: Integer containing the ID of the task to update
  - Required: Yes
  - Type: int
  - Constraints: Must exist in the tasks collection

- **title**: String containing the new task title
  - Required: No
  - Type: str or None
  - Default: None (no change if not provided)
  - Constraints: If provided, must be non-empty and non-whitespace

- **description**: String containing the new task description
  - Required: No
  - Type: str or None
  - Default: None (no change if not provided)
  - Constraints: None (can be empty)

### Return Value
The function returns a dictionary with the following keys:

- **success**: Boolean indicating if the operation was successful
  - True: Task was successfully updated
  - False: Task was not updated due to validation error

- **message**: String containing either confirmation or error message
  - Confirmation message when task is successfully updated
  - Error message when validation fails

### Example Usage

**Successful Update:**
```python
result = update_task(1, "Updated task title")
print(result)
# Output: {"success": True, "message": "Task 1 updated successfully."}
```

**With Description:**
```python
result = update_task(1, "Updated title", "Updated description")
print(result)
# Output: {"success": True, "message": "Task 1 updated successfully."}
```

**Error:**
```python
result = update_task(999, "Non-existent task")  # Task ID 999 doesn't exist
print(result)
# Output: {"success": False, "message": "Task with ID 999 does not exist."}
```

### Error Conditions
1. **Invalid Task ID**: When task_id does not exist in the collection
   - Returns: `{"success": False, "message": "Task with ID {task_id} does not exist."}`
   - Raises: ValueError

### State Changes
- Existing Task object in the collection has its attributes updated
- The task object remains the same instance but with modified values
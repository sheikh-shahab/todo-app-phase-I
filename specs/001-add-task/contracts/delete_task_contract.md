# Function Interface Contract: Delete Task

**Feature**: Delete Task (001-add-task)
**Date**: 2025-12-18
**Status**: Draft

## Overview

This contract defines the interface for deleting tasks in the console-based Todo application. It specifies the function signature, input parameters, outputs, and error conditions.

## Primary Function: delete_task

### Signature
```python
def delete_task(task_id: int) -> dict:
    """
    Delete an existing task from the task collection.

    Args:
        task_id (int): ID of the task to delete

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
- **task_id**: Integer containing the ID of the task to delete
  - Required: Yes
  - Type: int
  - Constraints: Must exist in the tasks collection

### Return Value
The function returns a dictionary with the following keys:

- **success**: Boolean indicating if the operation was successful
  - True: Task was successfully deleted
  - False: Task was not deleted due to validation error

- **message**: String containing either confirmation or error message
  - Confirmation message when task is successfully deleted
  - Error message when validation fails

### Example Usage

**Successful Deletion:**
```python
result = delete_task(1)
print(result)
# Output: {"success": True, "message": "Task 'Sample task' deleted successfully."}
```

**Error:**
```python
result = delete_task(999)  # Task ID 999 doesn't exist
print(result)
# Output: {"success": False, "message": "Task with ID 999 does not exist."}
```

### Error Conditions
1. **Invalid Task ID**: When task_id does not exist in the collection
   - Returns: `{"success": False, "message": "Task with ID {task_id} does not exist."}`
   - Raises: ValueError

### State Changes
- Task object is removed from the in-memory task collection
- The task can no longer be retrieved or modified
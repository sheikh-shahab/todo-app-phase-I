# Function Interface Contract: Complete Task

**Feature**: Complete Task (001-add-task)
**Date**: 2025-12-18
**Status**: Draft

## Overview

This contract defines the interface for marking tasks as complete in the console-based Todo application. It specifies the function signature, input parameters, outputs, and error conditions.

## Primary Function: complete_task

### Signature
```python
def complete_task(task_id: int) -> dict:
    """
    Mark an existing task as complete in the task collection.

    Args:
        task_id (int): ID of the task to mark as complete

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
- **task_id**: Integer containing the ID of the task to mark as complete
  - Required: Yes
  - Type: int
  - Constraints: Must exist in the tasks collection

### Return Value
The function returns a dictionary with the following keys:

- **success**: Boolean indicating if the operation was successful
  - True: Task was successfully marked as complete
  - False: Task was not marked as complete due to validation error

- **message**: String containing either confirmation or error message
  - Confirmation message when task is successfully marked as complete
  - Error message when validation fails

### Example Usage

**Successful Completion:**
```python
result = complete_task(1)
print(result)
# Output: {"success": True, "message": "Task 1 marked as complete."}
```

**Error:**
```python
result = complete_task(999)  # Task ID 999 doesn't exist
print(result)
# Output: {"success": False, "message": "Task with ID 999 does not exist."}
```

### Error Conditions
1. **Invalid Task ID**: When task_id does not exist in the collection
   - Returns: `{"success": False, "message": "Task with ID {task_id} does not exist."}`
   - Raises: ValueError

### State Changes
- Task object's 'completed' attribute is set to True
- The task status is updated in the in-memory collection
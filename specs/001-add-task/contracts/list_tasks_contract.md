# Function Interface Contract: List Tasks

**Feature**: List Tasks (001-add-task)
**Date**: 2025-12-18
**Status**: Draft

## Overview

This contract defines the interface for listing all tasks in the console-based Todo application. It specifies the function signature, input parameters, outputs, and behavior.

## Primary Function: get_all_tasks

### Signature
```python
def get_all_tasks() -> list:
    """
    Retrieve all tasks from the task collection.

    Args:
        None

    Returns:
        list: List of all Task objects in the collection
    """
```

### Parameters
- **None**

### Return Value
The function returns a list of Task objects containing all tasks in the collection.

### Example Usage
```python
tasks = get_all_tasks()
for task in tasks:
    print(f"[{task.id}] {task.title} - {'Completed' if task.completed else 'Pending'}")
```

### State Changes
- No state changes; purely a retrieval operation

## Secondary Function: format_task_display

### Signature
```python
def format_task_display(task) -> str:
    """
    Format a task for display purposes.

    Args:
        task: Task object to format

    Returns:
        str: Formatted string representation of the task
    """
```

### Purpose
This helper function formats a task for user-friendly display in the console interface.
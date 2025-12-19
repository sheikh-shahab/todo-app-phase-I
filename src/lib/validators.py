"""
Input validation utilities for the console-based Todo application.

This module provides validation functions for user input.
"""


def validate_task_title(title: str) -> bool:
    """
    Validates that task title is not empty or whitespace-only.
    
    Args:
        title: The task title to validate
        
    Returns:
        True if valid, False otherwise
    """
    return bool(title) and not title.isspace()
"""
Vercel API endpoint for the Todo application.

This file provides a web interface to the console-based Todo application,
allowing it to be deployed on Vercel.
"""
import json
from http import HTTPStatus
from src.services.task_service import TaskService

# Create a global task service instance for the API
task_service = TaskService()


def handle_request(event, context):
    """
    Handle incoming HTTP requests for the Todo API.
    
    Args:
        event: The request event from Vercel
        context: The request context from Vercel
        
    Returns:
        A response object with statusCode, headers, and body
    """
    method = event.get("httpMethod", "")
    path = event.get("path", "")
    body = event.get("body", "")
    
    # Parse the request body if it exists
    if body:
        try:
            body = json.loads(body)
        except:
            return create_response(HTTPStatus.BAD_REQUEST, {"error": "Invalid JSON in request body"})
    
    # Extract task ID from path if present
    task_id = None
    if path.startswith('/api/task/'):
        try:
            task_id = int(path.split('/')[-1])
        except ValueError:
            return create_response(HTTPStatus.BAD_REQUEST, {"error": "Invalid task ID"})
    
    # Route based on method and path
    if method == "GET":
        if path == '/api/tasks' or path == '/':
            return get_all_tasks()
        elif path.startswith('/api/task/') and task_id is not None:
            return get_task(task_id)
        else:
            return create_response(HTTPStatus.NOT_FOUND, {"error": "Endpoint not found"})
    
    elif method == "POST":
        if path == '/api/task':
            return create_task(body)
        else:
            return create_response(HTTPStatus.NOT_FOUND, {"error": "Endpoint not found"})
    
    elif method == "PUT":
        if path.startswith('/api/task/') and task_id is not None:
            return update_task(task_id, body)
        else:
            return create_response(HTTPStatus.NOT_FOUND, {"error": "Endpoint not found"})
    
    elif method == "DELETE":
        if path.startswith('/api/task/') and task_id is not None:
            return delete_task(task_id)
        else:
            return create_response(HTTPStatus.NOT_FOUND, {"error": "Endpoint not found"})
    
    elif method == "PATCH":
        if path.startswith('/api/task/') and task_id is not None:
            return toggle_task_completion(task_id, body)
        else:
            return create_response(HTTPStatus.NOT_FOUND, {"error": "Endpoint not found"})
    
    else:
        return create_response(HTTPStatus.METHOD_NOT_ALLOWED, {"error": "Method not allowed"})


def get_all_tasks():
    """Get all tasks."""
    try:
        tasks = task_service.get_all_tasks()
        task_dicts = []
        for task in tasks:
            task_dicts.append({
                "id": task.id,
                "title": task.title,
                "description": task.description,
                "completed": task.completed
            })
        return create_response(HTTPStatus.OK, {"tasks": task_dicts})
    except Exception as e:
        return create_response(HTTPStatus.INTERNAL_SERVER_ERROR, {"error": str(e)})


def get_task(task_id):
    """Get a specific task by ID."""
    try:
        if task_id not in task_service.tasks:
            return create_response(HTTPStatus.NOT_FOUND, {"error": f"Task with ID {task_id} not found"})
        
        task = task_service.tasks[task_id]
        task_dict = {
            "id": task.id,
            "title": task.title,
            "description": task.description,
            "completed": task.completed
        }
        return create_response(HTTPStatus.OK, task_dict)
    except Exception as e:
        return create_response(HTTPStatus.INTERNAL_SERVER_ERROR, {"error": str(e)})


def create_task(data):
    """Create a new task."""
    try:
        title = data.get("title", "")
        description = data.get("description", "")
        
        if not title:
            return create_response(HTTPStatus.BAD_REQUEST, {"error": "Title is required"})
        
        result = task_service.add_task(title, description)
        
        if result["success"]:
            return create_response(HTTPStatus.CREATED, result)
        else:
            return create_response(HTTPStatus.BAD_REQUEST, result)
    except Exception as e:
        return create_response(HTTPStatus.INTERNAL_SERVER_ERROR, {"error": str(e)})


def update_task(task_id, data):
    """Update a task."""
    try:
        if task_id not in task_service.tasks:
            return create_response(HTTPStatus.NOT_FOUND, {"error": f"Task with ID {task_id} not found"})
        
        title = data.get("title")
        description = data.get("description")
        
        result = task_service.update_task(task_id, title, description)
        
        if result["success"]:
            return create_response(HTTPStatus.OK, result)
        else:
            return create_response(HTTPStatus.BAD_REQUEST, result)
    except Exception as e:
        return create_response(HTTPStatus.INTERNAL_SERVER_ERROR, {"error": str(e)})


def delete_task(task_id):
    """Delete a task."""
    try:
        if task_id not in task_service.tasks:
            return create_response(HTTPStatus.NOT_FOUND, {"error": f"Task with ID {task_id} not found"})
        
        result = task_service.delete_task(task_id)
        
        if result["success"]:
            return create_response(HTTPStatus.OK, result)
        else:
            return create_response(HTTPStatus.BAD_REQUEST, result)
    except Exception as e:
        return create_response(HTTPStatus.INTERNAL_SERVER_ERROR, {"error": str(e)})


def toggle_task_completion(task_id, data):
    """Toggle task completion status."""
    try:
        if task_id not in task_service.tasks:
            return create_response(HTTPStatus.NOT_FOUND, {"error": f"Task with ID {task_id} not found"})
        
        completed = data.get("completed")
        
        if completed is True:
            result = task_service.complete_task(task_id)
        elif completed is False:
            result = task_service.incomplete_task(task_id)
        else:
            return create_response(HTTPStatus.BAD_REQUEST, {"error": "Request body must contain 'completed' field with boolean value"})
        
        if result["success"]:
            return create_response(HTTPStatus.OK, result)
        else:
            return create_response(HTTPStatus.BAD_REQUEST, result)
    except Exception as e:
        return create_response(HTTPStatus.INTERNAL_SERVER_ERROR, {"error": str(e)})


def create_response(status, body):
    """Create a Vercel-compatible response."""
    return {
        "statusCode": status.value if hasattr(status, 'value') else status,
        "headers": {
            "Content-Type": "application/json",
            "Access-Control-Allow-Origin": "*",
            "Access-Control-Allow-Methods": "GET, POST, PUT, DELETE, PATCH, OPTIONS",
            "Access-Control-Allow-Headers": "Content-Type",
        },
        "body": json.dumps(body)
    }


# For local testing
if __name__ == "__main__":
    import sys
    # This is for local testing purposes only
    print("This module is designed to run on Vercel.")
    print("To run locally, use the original console app with: python main.py")
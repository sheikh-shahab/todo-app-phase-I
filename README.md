# Console-based Todo Application

A simple, efficient console-based todo application built with Python.

## Features

- Add tasks with title and optional description
- View task list
- Update tasks
- Delete tasks
- Mark tasks as complete/incomplete

## Setup

1. Clone the repository
2. Ensure you have Python 3.13+ installed
3. Install dependencies: `pip install -r requirements.txt`
4. Run the application: `python src/cli/main.py`

## Usage

Run the application and use the following commands:
- `add`: Add a new task
- `list`: View all tasks
- `update`: Update a task
- `delete`: Remove a task
- `complete`: Mark task as complete
- `incomplete`: Mark task as incomplete
- `quit`: Exit the application

### Command Examples:

- `add`: Creates a new task by prompting for title and optional description
- `list`: Shows all tasks with their ID, title, description, and completion status
- `update`: Prompts for a task ID and new title/description values
- `delete`: Prompts for a task ID to remove from the list
- `complete`: Prompts for a task ID to mark as completed
- `incomplete`: Prompts for a task ID to mark as incomplete
- `quit`: Exits the application

## Architecture

The application follows a Model-Service-Interface architecture:

- **Model** (`src/models/task.py`): Defines the Task data structure
- **Service** (`src/services/task_service.py`): Contains business logic for task management
- **Interface** (`src/cli/main.py`): Handles console interactions

## Testing

To run the unit tests:

```bash
python -m pytest tests/unit/
```

## Development

All code is contained within the `src/` directory:

- `src/models/`: Data models
- `src/services/`: Business logic
- `src/cli/`: Command-line interface
- `src/lib/`: Utility functions
- `tests/unit/`: Unit tests
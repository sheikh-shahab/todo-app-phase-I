"""
Main CLI interface for the console-based Todo application.

This module provides the command-line interface for interacting with the
todo application, including commands for adding, listing, updating,
and managing tasks.
"""
import sys
import os
# Add the src directory to the path so imports work correctly when running as module
if __name__ == "__main__" and __package__ is None:
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from src.services.task_service import TaskService


def main():
    """
    Main function to run the todo application.
    """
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

        elif command == "list":
            tasks = service.get_all_tasks()
            if not tasks:
                print("No tasks available.")
            else:
                print("\nTask List:")
                for task in tasks:
                    status = "✓" if task.completed else "○"
                    desc = f" - {task.description}" if task.description else ""
                    print(f"  {status} [{task.id}] {task.title}{desc}")

        elif command == "update":
            try:
                task_id = int(input("Enter task ID to update: "))

                # Get current task to show existing values
                if task_id not in service.tasks:
                    print(f"✗ Error: Task with ID {task_id} does not exist.")
                    continue

                current_task = service.tasks[task_id]
                print(f"Current title: {current_task.title}")
                new_title_input = input("Enter new title (or press Enter to keep current): ").strip()
                new_title = new_title_input if new_title_input else None  # None means don't update

                print(f"Current description: {current_task.description or 'None'}")
                new_desc_input = input("Enter new description (or press Enter to keep current): ").strip()
                new_desc = new_desc_input if new_desc_input != "" else None  # None means don't update

                result = service.update_task(task_id, new_title, new_desc)

                if result["success"]:
                    print(f"✓ {result['message']}")
                else:
                    print(f"✗ Error: {result['message']}")

            except ValueError:
                print("✗ Error: Please enter a valid task ID (number).")

        elif command == "delete":
            try:
                task_id = int(input("Enter task ID to delete: "))

                result = service.delete_task(task_id)

                if result["success"]:
                    print(f"✓ {result['message']}")
                else:
                    print(f"✗ Error: {result['message']}")

            except ValueError:
                print("✗ Error: Please enter a valid task ID (number).")

        elif command == "complete":
            try:
                task_id = int(input("Enter task ID to mark as complete: "))

                result = service.complete_task(task_id)

                if result["success"]:
                    print(f"✓ {result['message']}")
                else:
                    print(f"✗ Error: {result['message']}")

            except ValueError:
                print("✗ Error: Please enter a valid task ID (number).")

        elif command == "incomplete":
            try:
                task_id = int(input("Enter task ID to mark as incomplete: "))

                result = service.incomplete_task(task_id)

                if result["success"]:
                    print(f"✓ {result['message']}")
                else:
                    print(f"✗ Error: {result['message']}")

            except ValueError:
                print("✗ Error: Please enter a valid task ID (number).")

        elif command == "quit":
            print("Goodbye!")
            break
        else:
            print("Unknown command. Available commands: add, list, update, delete, complete, incomplete, quit")


if __name__ == "__main__":
    main()
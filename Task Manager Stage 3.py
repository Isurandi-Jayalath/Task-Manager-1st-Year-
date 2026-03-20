# Author : E.B.I.I.Jayalath
# Student ID : 20242126
# SD1 Assignment Stage 3
# Date : 20 March 2025

# import statements
from datetime import datetime
import json

# List to store tasks as dictionaries {task_name, description, priority, due_date}
tasks = []


# Functions for CRUD Operations
def add_task():
    task_name = handle_input_taskname()
    description = handle_input_description()
    priority = handle_input_priority()
    due_date = handle_input_date()

    # Store as a dictionary instead of a list
    task = {
        "task_name": task_name,
        "description": description,
        "priority": priority,
        "due_date": due_date
    }
    tasks.append(task)
    print(f"Task added successfully.")


def handle_input_taskname():
    while True:
        try:
            task_name = str(input("Enter the task name: "))
            if not task_name.strip():
                raise ValueError("Task name cannot be empty.")
            return task_name
        except ValueError as e:
            print(f"Error: {e}")


def handle_input_description():
    while True:
        try:
            description = str(input("Enter the description: "))
            if not description.strip():
                raise ValueError("Description cannot be empty.")
            return description
        except ValueError as e:
            print(f"Error: {e}")


def handle_input_priority():
    while True:
        try:
            priority = str(input("Enter the priority (High/Medium/Low): "))
            if priority.lower() not in ["high", "medium", "low"]:
                raise ValueError("Priority must be one of: high, medium, low")
            return priority.lower()
        except ValueError as e:
            print(f"Error: {e}")


def handle_input_date():
    while True:
        try:
            due_date = input("Enter the due date (YYYY-MM-DD): ")
            if not due_date.strip():
                raise ValueError("Due date cannot be empty.")
            # Validate the date format using datetime
            try:
                valid_date = datetime.strptime(due_date, "%Y-%m-%d")
            except ValueError:
                raise ValueError("Invalid date format. Please enter the date in YYYY-MM-DD format.")
            return valid_date.strftime("%Y-%m-%d")
        except ValueError as e:
            print(f"Error: {e}")


def view_tasks():
    if len(tasks) == 0:
        print("No tasks available.")
    else:
        print("\n--- Task List ---")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. Task Name: {task['task_name']}, Description: {task['description']}, "
                  f"Priority: {task['priority']}, Due Date: {task['due_date']}")
        print("-----------------\n")


def update_task():
    try:
        task_name = str(input("Enter the name of the task to update: "))
        if not task_name.strip():
            raise ValueError("Task name cannot be empty.")

        task_found = False
        for task in tasks:
            if task["task_name"] == task_name:
                task_found = True

                new_description = str(input("Enter new description: "))
                if not new_description.strip():
                    raise ValueError("Description cannot be empty.")
                task["description"] = new_description

                new_priority = str(input("Enter new priority (High/Medium/Low): "))
                if new_priority.lower() not in ["high", "medium", "low"]:
                    raise ValueError("Priority must be one of: high, medium, low")
                task["priority"] = new_priority.lower()

                new_due_date = input("Enter the new due date (YYYY-MM-DD): ")
                if not new_due_date.strip():
                    raise ValueError("Due date cannot be empty.")
                try:
                    valid_date = datetime.strptime(new_due_date, "%Y-%m-%d")
                except ValueError:
                    raise ValueError("Invalid date format. Please enter the date in YYYY-MM-DD format.")
                task["due_date"] = valid_date.strftime("%Y-%m-%d")

                print("Task updated successfully.")
                return

        if not task_found:
            print("Task not found.")

    except ValueError as e:
        print(f"Error: {e}")


def delete_task():
    try:
        task_name = str(input("Enter the name of the task to delete: "))
        if not task_name.strip():
            raise ValueError("Task name cannot be empty.")

        task_found = False
        for task in tasks:
            if task["task_name"] == task_name:
                task_found = True
                tasks.remove(task)
                print("Task deleted successfully.")
                return

        if not task_found:
            print("Task not found.")

    except ValueError as e:
        print(f"Error: {e}")


# JSON file handling functions
def load_tasks_from_json():
    """Load tasks from a JSON file into the tasks list."""
    try:
        with open("tasks.json", "r") as file:
            loaded_tasks = json.load(file)  # Deserialize JSON into a list of dictionaries
            # Validate that each task has the required keys
            for task in loaded_tasks:
                if all(key in task for key in ["task_name", "description", "priority", "due_date"]):
                    tasks.append(task)
                else:
                    print(f"Warning: Skipping invalid task entry: {task}")
        print(f"Tasks loaded from file. {len(tasks)} task(s) found.")
    except FileNotFoundError:
        print("No previous tasks found, starting with an empty list.")
    except json.JSONDecodeError as e:
        print(f"Error reading JSON file: {e}. Starting with an empty list.")
    except Exception as e:
        print(f"Unexpected error loading tasks: {e}")


def save_tasks_to_json():
    """Save the current tasks list to a JSON file."""
    try:
        with open("tasks.json", "w") as file:
            json.dump(tasks, file, indent=4)  # Serialize list of dictionaries into JSON
        print("Tasks saved to JSON file.")
    except Exception as e:
        print(f"Error saving tasks: {e}")


if __name__ == "__main__":
    # Load existing tasks from JSON at the beginning
    load_tasks_from_json()

    while True:
        print("\nTask Manager")
        print("1. Add task")
        print("2. View tasks")
        print("3. Update task")
        print("4. Delete task")
        print("5. Save and exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            update_task()
        elif choice == "4":
            delete_task()
        elif choice == "5":
            save_tasks_to_json()
            print("Exiting program.")
            break
        else:
            print("Invalid choice, please try again.")
import json  # Import the JSON module for reading and writing to JSON files

# List of dictionaries for tasks
tasks = []

# Function to add a new task
def add_task():
    name = input("Enter task name: ")
    description = input("Enter task description: ")

    while True:
        priority = input("Enter task priority (Low/Medium/High): ")
        if priority not in ['Low', 'Medium', 'High']:
            print("Error: Invalid priority. Please choose from Low, Medium, High.")
        else:
            break

    while True:
        due_date = input("Enter due date (YYYY-MM-DD): ")
        parts = due_date.split("-")
        if len(parts) != 3 or not all(part.isdigit() for part in parts):
            print("Error: Invalid date format. Please use YYYY-MM-DD.")
        else:
            break

    task = {
        "name": name,
        "description": description,
        "priority": priority,
        "due_date": due_date
    }
    tasks.append(task)
    print("Task added successfully. (Remember to save before exiting)")

# Function to view tasks
def view_tasks():
    if not tasks:
        print("No tasks available.")
    else:
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task['name']} - {task['description']} (Priority: {task['priority']}, Due: {task['due_date']})")

# Function to update a task (save removed)
def update_task():
    view_tasks()
    if not tasks:
        return

    try:
        task_number = int(input("Enter task number to update: "))
        if not (1 <= task_number <= len(tasks)):
            print("Error: Invalid task number.")
            return

        index = task_number - 1

        name = input("Enter new task name (leave empty to keep unchanged): ")
        description = input("Enter new description (leave empty to keep unchanged): ")
        priority = input("Enter new priority (Low/Medium/High, leave empty to keep unchanged): ")
        due_date = input("Enter new due date (YYYY-MM-DD, leave empty to keep unchanged): ")

        if priority and priority not in ['Low', 'Medium', 'High']:
            print("Error: Invalid priority. Please choose from Low, Medium, High.")
            return

        if due_date:
            parts = due_date.split("-")
            if len(parts) != 3 or not all(part.isdigit() for part in parts):
                print("Error: Invalid date format. Please use YYYY-MM-DD.")
                return

        if name:
            tasks[index]['name'] = name
        if description:
            tasks[index]['description'] = description
        if priority:
            tasks[index]['priority'] = priority
        if due_date:
            tasks[index]['due_date'] = due_date

        print("Task updated successfully. (Remember to save before exiting)")
    except ValueError:
        print("Error: Invalid task number.")

# Function to delete a task
def delete_task():
    view_tasks()
    if not tasks:
        return

    try:
        task_number = int(input("Enter task number to delete: "))
        if not (1 <= task_number <= len(tasks)):
            print("Error: Invalid task number.")
            return

        tasks.pop(task_number - 1)
        print("Task deleted successfully. (Remember to save before exiting)")
    except ValueError:
        print("Error: Invalid task number.")

# Load tasks from JSON
def load_tasks_from_json():
    global tasks
    try:
        with open("tasks.json", "r") as file:
            tasks = json.load(file)
    except FileNotFoundError:
        tasks = []
    except json.JSONDecodeError:
        print("Warning: tasks.json is invalid or empty. Starting fresh.")
        tasks = []

# Save tasks to JSON
def save_tasks_to_json():
    try:
        with open("tasks.json", "w") as file:
            json.dump(tasks, file, indent=2)
    except Exception as e:
        print(f"Error saving tasks: {e}")

# Main loop
if __name__ == "__main__":
    load_tasks_from_json()

    while True:
        print("\nTask Manager Menu:")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Save & Exit")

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
            print("Tasks saved. Exiting...")
            break
        else:
            print("Invalid choice. Please try again.")


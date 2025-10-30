# List to store tasks
tasks = []

# Function to add a new task
def add_task():
    # Get task details from user input
    name = input("Enter task name: ")
    description = input("Enter task description: ")
    
    # Validate priority input
    while True:
        priority = input("Enter task priority (Low/Medium/High): ")
        if priority not in ['Low', 'Medium', 'High']:
            print("Error: Invalid priority. Please choose from Low, Medium, High.")
            continue
        else:
            break
    
    # Validate due date format
    while True:
        due_date = input("Enter due date (YYYY-MM-DD): ")
        parts = due_date.split("-")
        if len(parts) != 3 or not all(part.isdigit() for part in parts):
            print("Error: Invalid date format. Please use YYYY-MM-DD.")
            continue
        else:
            break
    
    # Create a dictionary for the task
    task = {
        'name': name,
        'description': description,
        'priority': priority,
        'due_date': due_date
    }
    
    # Add the task to the tasks list
    tasks.append(task)
    print("Task added successfully.")

# Function to view all tasks
def view_tasks():
    if not tasks:
        print("No tasks available.")
    else:
        # Display tasks with their details
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task['name']} - {task['description']} (Priority: {task['priority']}, Due: {task['due_date']})")

# Function to update an existing task
def update_task():
    view_tasks()  # Show current tasks
    if not tasks:
        return
    
    try:
        # Get task number to update
        task_number = int(input("Enter task number to update: "))
        if not (1 <= task_number <= len(tasks)):
            print("Error: Invalid task number.")
            return
        
        index = task_number - 1  # Convert to zero-based index
        
        # Get updated details from user
        name = input("Enter new task name (leave empty to keep unchanged): ")
        description = input("Enter new task description (leave empty to keep unchanged): ")
        priority = input("Enter new priority (Low/Medium/High, leave empty to keep unchanged): ")
        due_date = input("Enter new due date (YYYY-MM-DD, leave empty to keep unchanged): ")
        
        # Validate priority if changed
        if priority and priority not in ['Low', 'Medium', 'High']:
            print("Error: Invalid priority. Please choose from Low, Medium, High.")
            return
        
        # Validate due date format if changed
        if due_date:
            parts = due_date.split("-")
            if len(parts) != 3 or not all(part.isdigit() for part in parts):
                print("Error: Invalid date format. Please use YYYY-MM-DD.")
                return
        
        # Update only the fields that are provided
        if name:
            tasks[index]['name'] = name
        if description:
            tasks[index]['description'] = description
        if priority:
            tasks[index]['priority'] = priority
        if due_date:
            tasks[index]['due_date'] = due_date
        
        save_tasks_to_file()  # Save changes
        print("Task updated successfully.")
    except ValueError:
        print("Error: Invalid task number.")

# Function to delete a task
def delete_task():
    view_tasks()  # Show current tasks
    if not tasks:
        return
    
    try:
        # Get task number to delete
        task_number = int(input("Enter task number to delete: "))
        if not (1 <= task_number <= len(tasks)):
            print("Error: Invalid task number.")
            return
        
        # Remove task from list
        tasks.pop(task_number - 1)
        save_tasks_to_file()  # Save changes
        print("Task deleted successfully.")
    except ValueError:
        print("Error: Invalid task number.")

# Function to load tasks from a file
def load_tasks_from_file():
    global tasks
    try:
        with open('tasks.txt', 'r') as file:
            for line in file:
                if line.strip():  # Skip empty lines
                    name, description, priority, due_date = line.strip().split('|')
                    tasks.append({
                        'name': name,
                        'description': description,
                        'priority': priority,
                        'due_date': due_date
                    })
    except FileNotFoundError:
        tasks = []  # Initialize empty list if file not found
    except Exception as e:
        print(f"Warning: Error reading task file. Starting with empty task list. Error: {e}")
        tasks = []

# Function to save tasks to a file
def save_tasks_to_file():
    try:
        with open('tasks.txt', 'w') as file:
            for task in tasks:
                file.write(f"{task['name']}|{task['description']}|{task['priority']}|{task['due_date']}\n")
    except Exception as e:
        print(f"Error saving tasks: {e}")

# Main function to handle the task manager menu
def main():
    load_tasks_from_file()  # Load tasks at startup
    
    while True:
        # Display menu options
        print("\nTask Manager Menu:")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Save & Exit")
        
        # Get user choice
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
            print("Exiting Task Manager.")
            break
        else:
            print("Invalid choice. Please select a valid option.")

# Run the program if this script is executed
if __name__ == "__main__":
    main()

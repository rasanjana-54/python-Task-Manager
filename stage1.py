# List to store tasks
tasks = []

# Function to add a new task
def add_task():
    # Get task details from user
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
        date_parts = due_date.split("-")
        if len(date_parts) != 3 or not all(part.isdigit() for part in date_parts):
            print("Error: Invalid date format. Please use YYYY-MM-DD.")
            continue
        else:
            break
    
    # Create task dictionary and add to list
    task = {
        'name': name,
        'description': description,
        'priority': priority,
        'due_date': due_date
    }
    tasks.append(task)
    print("Task added successfully.")

# Function to display all tasks
def view_tasks():
    if not tasks:
        print("No tasks available.")
    else:
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task['name']} - {task['description']} (Priority: {task['priority']}, Due: {task['due_date']})")

# Function to update an existing task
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
        
        # Get new values from user (leave blank to keep existing values)
        name = input("Enter new task name (leave empty to keep unchanged): ")
        description = input("Enter new task description (leave empty to keep unchanged): ")
        priority = input("Enter new priority (Low/Medium/High, leave empty to keep unchanged): ")
        due_date = input("Enter new due date (YYYY-MM-DD, leave empty to keep unchanged): ")
        
        # Validate new priority if provided
        if priority and priority not in ['Low', 'Medium', 'High']:
            print("Error: Invalid priority. Please choose from Low, Medium, High.")
            return
        
        # Validate new due date format if provided
        if due_date:
            date_parts = due_date.split("-")
            if len(date_parts) != 3 or not all(part.isdigit() for part in date_parts):
                print("Error: Invalid date format. Please use YYYY-MM-DD.")
                return
        
        # Update task with new values
        if name:
            tasks[index]['name'] = name
        if description:
            tasks[index]['description'] = description
        if priority:
            tasks[index]['priority'] = priority
        if due_date:
            tasks[index]['due_date'] = due_date
        
        print("Task updated successfully.")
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
        
        # Remove task from the list
        tasks.pop(task_number - 1)
        print("Task deleted successfully.")
    except ValueError:
        print("Error: Invalid task number.")

# Main menu function to handle user interaction
def main():
    while True:
        print("\nTask Manager Menu:")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Exit")
        
        choice = input("Enter your choice: ")
        
        # Call appropriate function based on user choice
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

# Run the program if executed directly
if __name__ == "__main__":
    main()

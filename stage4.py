import json
import tkinter as tk
from tkinter import ttk

# ------------------------- Task Class -------------------------
class Task:
    def __init__(self, name, description, priority, due_date):
        self.name = name
        self.description = description
        self.priority = priority
        self.due_date = due_date

    def to_dict(self):
        return {
            "name": self.name,
            "description": self.description,
            "priority": self.priority,
            "due_date": self.due_date
        }

# --------------------- Task Manager Class ---------------------
class TaskManager:
    def __init__(self, json_file='tasks.json'):
        self.tasks = []
        self.json_file = json_file
        self.load_tasks_from_json()

    def load_tasks_from_json(self):
        try:
            with open(self.json_file, 'r') as file:
                data = json.load(file)
                self.tasks = [Task(**item) for item in data]
        except (FileNotFoundError, json.JSONDecodeError):
            self.tasks = []

    def get_filtered_tasks(self, name_filter=None, priority_filter=None, due_date_filter=None):
        filtered = self.tasks
        if name_filter:
            filtered = [t for t in filtered if name_filter.lower() in t.name.lower()]
        if priority_filter:
            filtered = [t for t in filtered if t.priority.lower() == priority_filter.lower()]
        if due_date_filter:
            filtered = [t for t in filtered if due_date_filter == t.due_date]
        return filtered

    def sort_tasks(self, sort_key='name'):
        self.tasks.sort(key=lambda t: getattr(t, sort_key).lower() if isinstance(getattr(t, sort_key), str) else getattr(t, sort_key))

# ---------------------- GUI Class -----------------------------
class TaskManagerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Personal Task Manager")
        self.task_manager = TaskManager()
        self.tree = None
        self.name_var = tk.StringVar()
        self.priority_var = tk.StringVar()
        self.date_var = tk.StringVar()
        self.setup_gui()

    def setup_gui(self):
        # Filter Section
        filter_frame = tk.Frame(self.root)
        filter_frame.pack(pady=10)

        tk.Label(filter_frame, text="Name:").grid(row=0, column=0, padx=5)
        tk.Entry(filter_frame, textvariable=self.name_var).grid(row=0, column=1, padx=5)

        tk.Label(filter_frame, text="Priority:").grid(row=0, column=2, padx=5)
        ttk.Combobox(filter_frame, textvariable=self.priority_var, values=["", "High", "Medium", "Low"]).grid(row=0, column=3, padx=5)

        tk.Label(filter_frame, text="Due Date:").grid(row=0, column=4, padx=5)
        tk.Entry(filter_frame, textvariable=self.date_var).grid(row=0, column=5, padx=5)

        tk.Button(filter_frame, text="Filter", command=self.apply_filter).grid(row=0, column=6, padx=10)

        # Treeview Table
        self.tree = ttk.Treeview(self.root, columns=("name", "description", "priority", "due_date"), show="headings")
        self.tree.heading("name", text="Name", command=lambda: self.sort_tasks("name"))
        self.tree.heading("description", text="Description")
        self.tree.heading("priority", text="Priority", command=lambda: self.sort_tasks("priority"))
        self.tree.heading("due_date", text="Due Date", command=lambda: self.sort_tasks("due_date"))

        for col in ("name", "description", "priority", "due_date"):
            self.tree.column(col, width=150, anchor="center")

        self.tree.pack(padx=10, pady=10, fill="both", expand=True)
        self.populate_tree()

    def populate_tree(self, tasks=None):
        for row in self.tree.get_children():
            self.tree.delete(row)

        if tasks is None:
            tasks = self.task_manager.tasks

        for task in tasks:
            self.tree.insert("", "end", values=(task.name, task.description, task.priority, task.due_date))

    def apply_filter(self):
        filtered = self.task_manager.get_filtered_tasks(
            name_filter=self.name_var.get(),
            priority_filter=self.priority_var.get(),
            due_date_filter=self.date_var.get()
        )
        self.populate_tree(filtered)

    def sort_tasks(self, sort_key):
        self.task_manager.sort_tasks(sort_key)
        self.populate_tree()

# -------------------- Main Program ---------------------------
if __name__ == "__main__":
    root = tk.Tk()
    app = TaskManagerGUI(root)
    root.mainloop()

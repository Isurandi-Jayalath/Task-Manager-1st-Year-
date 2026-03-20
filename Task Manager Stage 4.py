# Author : E.B.I.I.Jayalath
# Student ID : 20242126
# SD1 Assignment Stage 4
# Date : 20 March 2025

import json
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime


# Task Class: Represents a single task as an object
class Task:
    def __init__(self, task_name, description, priority, due_date):
        self.task_name = task_name
        self.description = description
        self.priority = priority
        self.due_date = due_date

    def to_dict(self):
        """Convert the Task object to a dictionary for JSON serialization."""
        return {"task_name": self.task_name, "description": self.description,
                "priority": self.priority, "due_date": self.due_date}


# TaskManager Class: Manages the task list and JSON persistence
class TaskManager:
    def __init__(self):
        self.tasks = []
        self.load_tasks_from_json()

    def load_tasks_from_json(self):
        """Load tasks from tasks.json into Task objects."""
        try:
            with open("tasks.json", "r") as file:
                for item in json.load(file):
                    if all(k in item for k in ["task_name", "description", "priority", "due_date"]):
                        self.tasks.append(Task(item["task_name"], item["description"],
                                               item["priority"], item["due_date"]))
        except FileNotFoundError:
            print("No previous tasks found, starting with an empty list.")
        except json.JSONDecodeError as e:
            print(f"Error reading JSON file: {e}")

    def save_tasks_to_json(self):
        """Save all Task objects to tasks.json."""
        try:
            with open("tasks.json", "w") as file:
                json.dump([t.to_dict() for t in self.tasks], file, indent=4)
        except Exception as e:
            print(f"Error saving tasks: {e}")

    def add_task(self, task_name, description, priority, due_date):
        self.tasks.append(Task(task_name, description, priority, due_date))
        self.save_tasks_to_json()

    def update_task(self, original_name, task_name, description, priority, due_date):
        for task in self.tasks:
            if task.task_name == original_name:
                task.task_name, task.description = task_name, description
                task.priority, task.due_date = priority, due_date
                self.save_tasks_to_json()
                return True
        return False

    def delete_task(self, task_name):
        for task in self.tasks:
            if task.task_name == task_name:
                self.tasks.remove(task)
                self.save_tasks_to_json()
                return True
        return False

    def get_filtered_tasks(self, name_filter="", priority_filter="All"):
        """Return tasks filtered by name and/or priority."""
        return [t for t in self.tasks
                if name_filter.lower() in t.task_name.lower()
                and (priority_filter == "All" or t.priority.lower() == priority_filter.lower())]

    def sort_tasks(self, task_list, column, reverse=False):
        """Sort a list of Task objects by the given column."""
        if column == "priority":
            order = {"high": 0, "medium": 1, "low": 2}
            return sorted(task_list, key=lambda t: order.get(t.priority.lower(), 3), reverse=reverse)
        elif column == "due_date":
            return sorted(task_list,
                          key=lambda t: datetime.strptime(t.due_date, "%Y-%m-%d") if t.due_date else datetime.max,
                          reverse=reverse)
        return sorted(task_list, key=lambda t: getattr(t, column).lower(), reverse=reverse)


# TaskManagerGUI Class: Builds and manages the Tkinter GUI
class TaskManagerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Personal Task Manager")
        self.root.geometry("900x560")
        self.manager = TaskManager()
        self.sort_reverse = {col: False for col in ["task_name", "description", "priority", "due_date"]}
        self.setup_gui()
        self.populate_tree(self.manager.tasks)

    def setup_gui(self):
        """Create all GUI widgets and layout."""
        title_frame = tk.Frame(self.root, bg="#4a7abc", pady=6)
        title_frame.pack(fill="x")
        tk.Label(title_frame, text="Personal Task Manager",
                 font=("Helvetica", 15, "bold"), bg="#4a7abc", fg="white").pack()

        ff = tk.LabelFrame(self.root, text="Search & Filter", padx=10, pady=6)
        ff.pack(fill="x", padx=10, pady=(8, 0))
        tk.Label(ff, text="Search by Name:").grid(row=0, column=0, sticky="w")
        self.search_var = tk.StringVar()
        tk.Entry(ff, textvariable=self.search_var, width=22).grid(row=0, column=1, padx=(4, 18))
        tk.Label(ff, text="Filter by Priority:").grid(row=0, column=2, sticky="w")
        self.priority_var = tk.StringVar(value="All")
        ttk.Combobox(ff, textvariable=self.priority_var, values=["All", "High", "Medium", "Low"],
                     state="readonly", width=10).grid(row=0, column=3, padx=(4, 18))
        tk.Button(ff, text="Apply Filter", command=self.apply_filter,
                  bg="#4a7abc", fg="white", width=12).grid(row=0, column=4, padx=4)
        tk.Button(ff, text="Clear Filter", command=self.clear_filter, width=12).grid(row=0, column=5, padx=4)

        tf = tk.Frame(self.root)
        tf.pack(fill="both", expand=True, padx=10, pady=8)
        cols = ("task_name", "description", "priority", "due_date")
        self.tree = ttk.Treeview(tf, columns=cols, show="headings", height=14)
        col_config = {"task_name": ("Task Name", 180), "description": ("Description", 300),
                      "priority": ("Priority", 100), "due_date": ("Due Date", 110)}
        for col, (label, width) in col_config.items():
            self.tree.heading(col, text=label, command=lambda c=col: self.sort_by_column(c))
            self.tree.column(col, width=width, anchor="center")
        vs = ttk.Scrollbar(tf, orient="vertical", command=self.tree.yview)
        hs = ttk.Scrollbar(tf, orient="horizontal", command=self.tree.xview)
        self.tree.configure(yscrollcommand=vs.set, xscrollcommand=hs.set)
        self.tree.grid(row=0, column=0, sticky="nsew")
        vs.grid(row=0, column=1, sticky="ns")
        hs.grid(row=1, column=0, sticky="ew")
        tf.rowconfigure(0, weight=1)
        tf.columnconfigure(0, weight=1)
        self.tree.tag_configure("high", foreground="#cc0000")
        self.tree.tag_configure("medium", foreground="#e07b00")
        self.tree.tag_configure("low", foreground="#1a7a1a")

        bf = tk.Frame(self.root, pady=6)
        bf.pack()
        for text, color, cmd in [("Add Task", "#28a745", self.open_add_window),
                                  ("Edit Task", "#007bff", self.open_edit_window),
                                  ("Delete Task", "#dc3545", self.delete_selected_task)]:
            tk.Button(bf, text=text, bg=color, fg="white", width=13, command=cmd).pack(side="left", padx=6)

        self.status_var = tk.StringVar(value="Ready.")
        tk.Label(self.root, textvariable=self.status_var, bd=1, relief="sunken",
                 anchor="w").pack(fill="x", side="bottom")

    def populate_tree(self, task_list):
        """Clear and repopulate the Treeview with the given task list."""
        for row in self.tree.get_children():
            self.tree.delete(row)
        for task in task_list:
            tag = task.priority.lower() if task.priority.lower() in ["high", "medium", "low"] else ""
            self.tree.insert("", "end",
                             values=(task.task_name, task.description,
                                     task.priority.capitalize(), task.due_date), tags=(tag,))
        self.status_var.set(f"Showing {len(task_list)} task(s).")

    def apply_filter(self):
        filtered = self.manager.get_filtered_tasks(self.search_var.get().strip(), self.priority_var.get())
        self.populate_tree(filtered)

    def clear_filter(self):
        self.search_var.set("")
        self.priority_var.set("All")
        self.populate_tree(self.manager.tasks)

    def sort_by_column(self, column):
        """Sort displayed tasks by the clicked column header."""
        self.sort_reverse[column] = not self.sort_reverse[column]
        filtered = self.manager.get_filtered_tasks(self.search_var.get().strip(), self.priority_var.get())
        self.populate_tree(self.manager.sort_tasks(filtered, column, self.sort_reverse[column]))

    def _task_form(self, win, prefill=None):
        """Build a reusable task input form and return field entries."""
        labels = ["Task Name", "Description", "Priority (High/Medium/Low)", "Due Date (YYYY-MM-DD)"]
        keys = ["task_name", "description", "priority", "due_date"]
        fields = {}
        for i, (label, key) in enumerate(zip(labels, keys)):
            tk.Label(win, text=label + ":").grid(row=i, column=0, sticky="w", padx=14, pady=7)
            entry = tk.Entry(win, width=28)
            if prefill:
                entry.insert(0, prefill[i])
            entry.grid(row=i, column=1, padx=10, pady=7)
            fields[key] = entry
        return fields, len(labels)

    def _validate_and_get(self, fields, win):
        """Validate form fields and return values, or None on error."""
        name = fields["task_name"].get().strip()
        desc = fields["description"].get().strip()
        pri = fields["priority"].get().strip().lower()
        date = fields["due_date"].get().strip()
        if not name:
            messagebox.showerror("Error", "Task name cannot be empty.", parent=win); return None
        if not desc:
            messagebox.showerror("Error", "Description cannot be empty.", parent=win); return None
        if pri not in ["high", "medium", "low"]:
            messagebox.showerror("Error", "Priority must be high, medium, or low.", parent=win); return None
        try:
            datetime.strptime(date, "%Y-%m-%d")
        except ValueError:
            messagebox.showerror("Error", "Use YYYY-MM-DD date format.", parent=win); return None
        return name, desc, pri, date

    def open_add_window(self):
        win = tk.Toplevel(self.root)
        win.title("Add Task"); win.geometry("400x265"); win.resizable(False, False); win.grab_set()
        fields, row_count = self._task_form(win)
        def submit():
            data = self._validate_and_get(fields, win)
            if data:
                self.manager.add_task(*data)
                self.populate_tree(self.manager.tasks)
                self.status_var.set(f"Task '{data[0]}' added successfully.")
                win.destroy()
        tk.Button(win, text="Add Task", bg="#28a745", fg="white", command=submit,
                  width=12).grid(row=row_count, column=0, padx=14, pady=12)
        tk.Button(win, text="Cancel", command=win.destroy, width=12).grid(row=row_count, column=1, pady=12)

    def open_edit_window(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("No Selection", "Please select a task to edit."); return
        values = self.tree.item(selected[0], "values")
        original_name = values[0]
        win = tk.Toplevel(self.root)
        win.title("Edit Task"); win.geometry("400x265"); win.resizable(False, False); win.grab_set()
        fields, row_count = self._task_form(win, prefill=[values[0], values[1], values[2].lower(), values[3]])
        def submit():
            data = self._validate_and_get(fields, win)
            if data:
                self.manager.update_task(original_name, *data)
                self.populate_tree(self.manager.tasks)
                self.status_var.set(f"Task '{data[0]}' updated successfully.")
                win.destroy()
        tk.Button(win, text="Save Changes", bg="#007bff", fg="white", command=submit,
                  width=12).grid(row=row_count, column=0, padx=14, pady=12)
        tk.Button(win, text="Cancel", command=win.destroy, width=12).grid(row=row_count, column=1, pady=12)

    def delete_selected_task(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("No Selection", "Please select a task to delete."); return
        task_name = self.tree.item(selected[0], "values")[0]
        if messagebox.askyesno("Confirm Delete", f"Delete '{task_name}'?"):
            self.manager.delete_task(task_name)
            self.populate_tree(self.manager.tasks)
            self.status_var.set(f"Task '{task_name}' deleted.")


if __name__ == "__main__":
    root = tk.Tk()
    app = TaskManagerGUI(root)
    root.mainloop()
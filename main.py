import tkinter as tk
from tkinter import messagebox
import json
import os

FILE_NAME = "tasks.json"


class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("To-Do List Application")
        self.root.geometry("600x500")
        self.root.resizable(False, False)

        self.tasks = []
        self.load_tasks()

        # Heading
        heading = tk.Label(
            root,
            text="TO-DO LIST",
            font=("Arial", 22, "bold"),
            fg="blue"
        )
        heading.pack(pady=10)

        # Entry Frame
        entry_frame = tk.Frame(root)
        entry_frame.pack(pady=10)

        self.task_entry = tk.Entry(entry_frame, width=40, font=("Arial", 12))
        self.task_entry.grid(row=0, column=0, padx=5)

        add_btn = tk.Button(
            entry_frame,
            text="Add Task",
            command=self.add_task,
            bg="green",
            fg="white"
        )
        add_btn.grid(row=0, column=1)

        # Listbox
        self.task_listbox = tk.Listbox(
            root,
            width=60,
            height=15,
            font=("Arial", 12)
        )
        self.task_listbox.pack(pady=10)

        self.refresh_listbox()

        # Buttons Frame
        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=10)

        update_btn = tk.Button(
            btn_frame,
            text="Update",
            width=12,
            command=self.update_task,
            bg="orange"
        )
        update_btn.grid(row=0, column=0, padx=5)

        delete_btn = tk.Button(
            btn_frame,
            text="Delete",
            width=12,
            command=self.delete_task,
            bg="red",
            fg="white"
        )
        delete_btn.grid(row=0, column=1, padx=5)

        complete_btn = tk.Button(
            btn_frame,
            text="Completed",
            width=12,
            command=self.mark_completed,
            bg="blue",
            fg="white"
        )
        complete_btn.grid(row=0, column=2, padx=5)

    # --------------------
    # File Handling
    # --------------------
    def load_tasks(self):
        if os.path.exists(FILE_NAME):
            try:
                with open(FILE_NAME, "r") as file:
                    self.tasks = json.load(file)
            except:
                self.tasks = []

    def save_tasks(self):
        with open(FILE_NAME, "w") as file:
            json.dump(self.tasks, file, indent=4)

    # --------------------
    # Task Operations
    # --------------------
    def add_task(self):
        task = self.task_entry.get().strip()

        if task == "":
            messagebox.showwarning("Warning", "Task cannot be empty!")
            return

        self.tasks.append({
            "task": task,
            "completed": False
        })

        self.save_tasks()
        self.refresh_listbox()
        self.task_entry.delete(0, tk.END)

    def update_task(self):
        try:
            selected = self.task_listbox.curselection()[0]

            new_task = self.task_entry.get().strip()

            if new_task == "":
                messagebox.showwarning(
                    "Warning",
                    "Enter updated task!"
                )
                return

            self.tasks[selected]["task"] = new_task

            self.save_tasks()
            self.refresh_listbox()
            self.task_entry.delete(0, tk.END)

        except:
            messagebox.showerror(
                "Error",
                "Select a task to update."
            )

    def delete_task(self):
        try:
            selected = self.task_listbox.curselection()[0]

            del self.tasks[selected]

            self.save_tasks()
            self.refresh_listbox()

        except:
            messagebox.showerror(
                "Error",
                "Select a task to delete."
            )

    def mark_completed(self):
        try:
            selected = self.task_listbox.curselection()[0]

            self.tasks[selected]["completed"] = True

            self.save_tasks()
            self.refresh_listbox()

        except:
            messagebox.showerror(
                "Error",
                "Select a task."
            )

    # --------------------
    # UI Update
    # --------------------
    def refresh_listbox(self):
        self.task_listbox.delete(0, tk.END)

        for task in self.tasks:
            status = "✔" if task["completed"] else "✖"
            self.task_listbox.insert(
                tk.END,
                f"{status} {task['task']}"
            )


# Main Program
if __name__ == "__main__":
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()
import tkinter as tk
from tkinter import messagebox, simpledialog

class Task:
    def __init__(self, description):
        self.description = description
        self.completed = False

    def __str__(self):
        return self.description + (" (Done)" if self.completed else "")

class ToDoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("To-Do List Application")
        self.tasks = []

        self.frame = tk.Frame(root)
        self.frame.pack(padx=10, pady=10)

        self.listbox = tk.Listbox(self.frame, width=40, height=10)
        self.listbox.pack(side=tk.LEFT, fill=tk.BOTH)

        self.scrollbar = tk.Scrollbar(self.frame, orient="vertical")
        self.scrollbar.config(command=self.listbox.yview)
        self.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.listbox.config(yscrollcommand=self.scrollbar.set)

        self.entry = tk.Entry(root, width=40)
        self.entry.pack(pady=5)

        self.add_button = tk.Button(root, text="Add Task", command=self.add_task)
        self.add_button.pack(pady=2)

        self.complete_button = tk.Button(root, text="Mark as Complete", command=self.complete_task)
        self.complete_button.pack(pady=2)

        self.remove_button = tk.Button(root, text="Remove Task", command=self.remove_task)
        self.remove_button.pack(pady=2)

    def add_task(self):
        desc = self.entry.get().strip()
        if desc:
            task = Task(desc)
            self.tasks.append(task)
            self.update_listbox()
            self.entry.delete(0, tk.END)
        else:
            messagebox.showwarning("Input Error", "Please enter a task description.")

    def complete_task(self):
        idx = self.listbox.curselection()
        if idx:
            self.tasks[idx[0]].completed = True
            self.update_listbox()
        else:
            messagebox.showwarning("Selection Error", "Please select a task to mark as complete.")

    def remove_task(self):
        idx = self.listbox.curselection()
        if idx:
            del self.tasks[idx[0]]
            self.update_listbox()
        else:
            messagebox.showwarning("Selection Error", "Please select a task to remove.")

    def update_listbox(self):
        self.listbox.delete(0, tk.END)
        for task in self.tasks:
            display = task.description + (" (Done)" if task.completed else "")
            self.listbox.insert(tk.END, display)

def main():
    root = tk.Tk()
    app = ToDoApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()

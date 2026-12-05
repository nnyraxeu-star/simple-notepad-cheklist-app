import tkinter as tk
from tkinter import ttk, scrolledtext
import json
import os

DIARY_FILE = "diary.txt"
TASKS_FILE = "tasks.json"

root = tk.Tk()
root.title("My Notepad")
root.geometry("500x500")

notebook = ttk.Notebook(root)
notebook.pack(fill="both", expand=True)

# --- Diary tab ---
diary_frame = tk.Frame(notebook)
notebook.add(diary_frame, text="Diary")

diary_box = scrolledtext.ScrolledText(diary_frame, font=("Arial", 12), wrap="word")
diary_box.pack(fill="both", expand=True, padx=5, pady=5)

if os.path.exists(DIARY_FILE):
    with open(DIARY_FILE, encoding="utf-8") as f:
        diary_box.insert("1.0", f.read())


def save_diary(event=None):
    with open(DIARY_FILE, "w", encoding="utf-8") as f:
        f.write(diary_box.get("1.0", "end-1c"))


diary_box.bind("<KeyRelease>", save_diary)

# --- Checklist tab ---
tasks_frame = tk.Frame(notebook)
notebook.add(tasks_frame, text="Checklist")

entry_row = tk.Frame(tasks_frame)
entry_row.pack(fill="x", padx=5, pady=5)

task_entry = tk.Entry(entry_row, font=("Arial", 12))
task_entry.pack(side="left", fill="x", expand=True)

list_frame = tk.Frame(tasks_frame)
list_frame.pack(fill="both", expand=True, padx=5)

tasks = []  # each item: {"text": "...", "done": True/False}


def load_tasks():
    global tasks
    if os.path.exists(TASKS_FILE):
        try:
            with open(TASKS_FILE) as f:
                tasks = json.load(f)
        except (json.JSONDecodeError, OSError):
            tasks = []


def save_tasks():
    with open(TASKS_FILE, "w") as f:
        json.dump(tasks, f)


def refresh_tasks():
    for widget in list_frame.winfo_children():
        widget.destroy()

    for i, task in enumerate(tasks):
        var = tk.BooleanVar(value=task["done"])

        def on_toggle(i=i, var=var):
            tasks[i]["done"] = var.get()
            save_tasks()
            refresh_tasks()

        row = tk.Frame(list_frame)
        row.pack(fill="x", pady=2)

        chk = tk.Checkbutton(row, variable=var, command=on_toggle)
        chk.pack(side="left")

        label = tk.Label(row, text=task["text"], font=("Arial", 11), anchor="w")
        if task["done"]:
            label.config(fg="gray")
        label.pack(side="left", fill="x", expand=True)

        def on_delete(i=i):
            tasks.pop(i)
            save_tasks()
            refresh_tasks()

        del_btn = tk.Button(row, text="X", fg="red", command=on_delete)
        del_btn.pack(side="right")


def add_task(event=None):
    text = task_entry.get().strip()
    if text:
        tasks.append({"text": text, "done": False})
        task_entry.delete(0, tk.END)
        save_tasks()
        refresh_tasks()


add_btn = tk.Button(entry_row, text="Add", command=add_task)
add_btn.pack(side="left", padx=5)

task_entry.bind("<Return>", add_task)

load_tasks()
refresh_tasks()

root.mainloop()
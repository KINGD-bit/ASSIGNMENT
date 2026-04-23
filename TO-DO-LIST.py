import json
import os

FILE_NAME = "tasks.json"
tasks = []



def load_tasks():
    global tasks
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            try:
                tasks = json.load(file)
            except:
                tasks = []
    else:
        tasks = []

def save_tasks():
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)

def add_task():
    task = input("Enter your task: ")
    tasks.append({"task": task, "done": False})
    save_tasks()
    print("Task added and saved.")

def view_tasks():
    if not tasks:
        print("No tasks available.")
        return
    
    print("\nYour Tasks:")
    for i, t in enumerate(tasks):
        status = "✔" if t["done"] else "✘"
        print(f"{i}. {t['task']} [{status}]")

def complete_task():
    view_tasks()
    try:
        index = int(input("Enter task number to mark complete: "))
        tasks[index]["done"] = True
        save_tasks()
        print("Task marked as complete.")
    except:
        print("Invalid input.")

def delete_task():
    view_tasks()
    try:
        index = int(input("Enter task number to delete: "))
        tasks.pop(index)
        save_tasks()
        print("Task deleted.")
    except:
        print("Invalid input.")



def menu():
    while True:
        print("\n--- TO-DO LIST ---")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Complete Task")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            complete_task()
        elif choice == "4":
            delete_task()
        elif choice == "5":
            print("Goodbye.")
            break
        else:
            print("Invalid choice. Try again.")


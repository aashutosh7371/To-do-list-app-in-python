# To-Do List App in Python

tasks = []

def show_menu():
    print("\n--- TO-DO LIST MENU ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Exit")

def add_task():
    task = input("Enter new task: ")
    tasks.append(task)
    print(f"Task  '{task}' added sucessfully!")

def view_tasks():
    if not tasks:
         print("No tasks available.")
    else:
        print("\nYour Tasks:")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")
def delete_task():  
    view_tasks()
    if tasks:
    
            task_no = int(input("Enter task number to delete: "))
            removed = tasks.pop(task_no - 1)
            print(f"Task ")               


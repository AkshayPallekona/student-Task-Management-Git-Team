
tasks = []

def add_task():
    task = input("Enter task name: ")
    tasks.append({"task": task, "completed": False})
    print("Task added successfully!")

def view_tasks():
    if not tasks:
        print("No tasks available.")
    for i, task in enumerate(tasks, 1):
        status = "Completed" if task["completed"] else "Pending"
        print(i, task["task"], "-", status)

def complete_task():
    view_tasks()
    number = int(input("Enter task number to complete: "))
    if 1 <= number <= len(tasks):
        tasks[number - 1]["completed"] = True
        print("Task completed!")
    else:
        print("Invalid task number.")

def delete_task():
    view_tasks()
    number = int(input("Enter task number to delete: "))
    if 1 <= number <= len(tasks):
        tasks.pop(number - 1)
        print("Task deleted!")
    else:
        print("Invalid task number.")

while True:
    print("\n--- TASK MANAGEMENT ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Complete Task")
    print("4. Delete Task")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        complete_task()
    elif choice == "4":
        delete_task()
    elif choice == "5":
        break
    else:
        print("Invalid choice!")

    #Completed

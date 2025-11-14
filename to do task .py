# todo.py — Simple Console-Based To-Do List App
# Uses lists + file handling (open, read, write)

TASK_FILE = "tasks.txt"


# ----------- LOAD TASKS FROM FILE -----------
def load_tasks():
    tasks = []
    try:
        with open(TASK_FILE, "r") as file:
            for line in file:
                tasks.append(line.strip())
    except FileNotFoundError:
        open(TASK_FILE, "w").close()  # create empty file if not exists
    return tasks


# ----------- SAVE TASKS TO FILE -----------
def save_tasks(tasks):
    with open(TASK_FILE, "w") as file:
        for t in tasks:
            file.write(t + "\n")


# ----------- ADD A TASK -----------
def add_task(tasks):
    task = input("Enter task: ")
    tasks.append(task)
    save_tasks(tasks)
    print("Task added successfully!")


# ----------- REMOVE A TASK -----------
def remove_task(tasks):
    view_tasks(tasks)
    try:
        num = int(input("Enter task number to remove: "))
        removed = tasks.pop(num - 1)
        save_tasks(tasks)
        print(f"Removed: {removed}")
    except:
        print("Invalid task number")


# ----------- VIEW TASKS -----------
def view_tasks(tasks):
    print("\n---- Your Tasks ----")
    if not tasks:
        print("No tasks found!")
    else:
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")
    print("--------------------\n")


# ----------- MAIN MENU -----------
def main():
    tasks = load_tasks()

    while True:
        print("===== TO-DO LIST APP =====")
        print("1. Add Task")
        print("2. Remove Task")
        print("3. View Tasks")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            remove_task(tasks)
        elif choice == "3":
            view_tasks(tasks)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.\n")


# Run the app
if __name__ == "__main__":
    main()

TASK_FILE = "tasks.txt"

def load_tasks():
    try:
        with open(TASK_FILE, "r", encoding="utf-8") as file:
            tasks = [line.strip() for line in file.readlines()]
        return tasks
    except FileNotFoundError:
        return []

def save_tasks(tasks):
    with open(TASK_FILE, "w", encoding="utf-8") as file:
        for task in tasks:
            file.write(task + "\n")

def show_tasks(tasks):
    if not tasks:
        print("No tasks available.")
    else:
        print("\nTo-Do List:")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")

def main():
    tasks = load_tasks()

    while True:
        print("\n===== To-Do List =====")
        print("1. Add Task")
        print("2. Delete Task")
        print("3. Mark Completed")
        print("4. Show Tasks")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            task = input("Enter new task: ")
            tasks.append("[ ] " + task)
            save_tasks(tasks)

        elif choice == "2":
            show_tasks(tasks)
            task_no = int(input("Enter task number to delete: "))
            if 0 < task_no <= len(tasks):
                tasks.pop(task_no - 1)
                save_tasks(tasks)
            else:
                print("Invalid task number!")

        elif choice == "3":
            show_tasks(tasks)
            task_no = int(input("Enter completed task number: "))
            if 0 < task_no <= len(tasks):
                tasks[task_no - 1] = "[✔] " + tasks[task_no - 1][4:]
                save_tasks(tasks)
            else:
                print("Invalid task number!")

        elif choice == "4":
            show_tasks(tasks)

        elif choice == "5":
            print("Exiting To-Do App.")
            break

        else:
            print("Invalid choice!")

main()
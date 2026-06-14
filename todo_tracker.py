# todo_tracker.py
# A simple command-line to-do list tracker
# Built for CSC course Python prototype assignment

tasks = []

def show_menu():
    print("\n===== To-Do Tracker =====")
    print("1. View all tasks")
    print("2. Add a task")
    print("3. Mark task as complete")
    print("4. Delete a task")
    print("5. Quit")
    print("=========================")

def view_tasks():
    if not tasks:
        print("\nNo tasks yet. Add one!")
        return
    print("\nYour Tasks:")
    for i, task in enumerate(tasks, start=1):
        status = "[Done]" if task["done"] else "[ ]"
        print(f"  {i}. {status} {task['name']}")

def add_task():
    name = input("\nEnter task name: ").strip()
    if name:
        tasks.append({"name": name, "done": False})
        print(f"Task '{name}' added!")
    else:
        print("Task name cannot be empty.")

def complete_task():
    view_tasks()
    if not tasks:
        return
    try:
        num = int(input("\nEnter task number to mark complete: "))
        if 1 <= num <= len(tasks):
            tasks[num - 1]["done"] = True
            print(f"Task '{tasks[num - 1]['name']}' marked as complete!")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

def delete_task():
    view_tasks()
    if not tasks:
        return
    try:
        num = int(input("\nEnter task number to delete: "))
        if 1 <= num <= len(tasks):
            removed = tasks.pop(num - 1)
            print(f"Task '{removed['name']}' deleted.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

def main():
    print("Welcome to your To-Do Tracker!")
    while True:
        show_menu()
        choice = input("Choose an option (1-5): ").strip()
        if choice == "1":
            view_tasks()
        elif choice == "2":
            add_task()
        elif choice == "3":
            complete_task()
        elif choice == "4":
            delete_task()
        elif choice == "5":
            print("\nGoodbye! Stay productive.")
            break
        else:
            print("Invalid choice. Please enter 1-5.")

if __name__ == "__main__":
    main()
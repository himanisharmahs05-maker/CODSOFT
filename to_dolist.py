# Simple To-Do List Program in Python

todo = []

def display_menu():
    print("\n----- TO DO LIST -----")
    print("1. Show all tasks")
    print("2. Add a task")
    print("3. Edit a task")
    print("4. Complete a task")
    print("5. Remove a task")
    print("6. Exit")

def show_tasks():
    if len(todo) == 0:
        print("\nNo tasks added yet.")
        return

    print("\nYour Tasks:")
    for i in range(len(todo)):
        t = todo[i]
        if t["done"]:
            print(f"{i+1}. {t['name']}  (Completed)")
        else:
            print(f"{i+1}. {t['name']}  (Pending)")

def add_task():
    name = input("\nEnter task: ")
    todo.append({"name": name, "done": False})
    print("Task added.")

def edit_task():
    show_tasks()
    if len(todo) == 0:
        return
    
    try:
        n = int(input("\nEnter task number to edit: "))
        if 1 <= n <= len(todo):
            new_name = input("New task name: ")
            todo[n-1]["name"] = new_name
            print("Task updated.")
        else:
            print("Invalid number.")
    except ValueError:
        print("Enter a valid number.")

def complete_task():
    show_tasks()
    if len(todo) == 0:
        return
    
    try:
        n = int(input("\nEnter task number to mark complete: "))
        if 1 <= n <= len(todo):
            todo[n-1]["done"] = True
            print("Task marked complete.")
        else:
            print("Invalid number.")
    except ValueError:
        print("Enter a valid number.")

def remove_task():
    show_tasks()
    if len(todo) == 0:
        return

    try:
        n = int(input("\nEnter task number to remove: "))
        if 1 <= n <= len(todo):
            todo.pop(n-1)
            print("Task removed.")
        else:
            print("Invalid number.")
    except ValueError:
        print("Enter a valid number.")

# Main loop
while True:
    display_menu()
    choice = input("\nChoose an option: ")

    if choice == "1":
        show_tasks()
    elif choice == "2":
        add_task()
    elif choice == "3":
        edit_task()
    elif choice == "4":
        complete_task()
    elif choice == "5":
        remove_task()
    elif choice == "6":
        print("Goodbye!")
        break
    else:
        print("Invalid option. Try again.")

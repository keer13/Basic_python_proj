tasks = []

while True:
    print("1.add a task")
    print("2.view tasks")
    print("3.delete a task")
    print("4.exit")

    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Invalid choice. Please try again.")
        continue

    if choice == 1:
        task = input("Enter the task: ").strip()
        if task:
            tasks.append(task)
            print("Task added successfully.")
        else:
            print("Task cannot be empty.")
    elif choice == 2:
        if tasks:
            print("Your tasks:")
            for index, task in enumerate(tasks, 1):
                print(f"{index}. {task}")
        else:
            print("No tasks to show.")
    elif choice == 3:
        if not tasks:
            print("No tasks to delete.")
        else:
            task = input("Enter the task to delete: ").strip()
            if task in tasks:
                tasks.remove(task)
                print("Task deleted successfully.")
            else:
                print("Task not found.")
    elif choice == 4:
        print("Exiting the program.")
        break
    else:
        print("Invalid choice. Please try again.")
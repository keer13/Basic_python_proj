tasks = []

while True:
    print("\. Add a task")
    print("2. View tasks")
    print("3. Delete a task")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        task = input("Enter the task: ")
        tasks.append(task)
        print("Task added successfully.")

    elif choice == 2:
        if tasks:
            print("\nTasks:")
            for i, task in(tasks):
                print(task)
        else:
            print("No tasks to show.")

    elif choice == 3:
        task = input("Enter the task to delete: ")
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
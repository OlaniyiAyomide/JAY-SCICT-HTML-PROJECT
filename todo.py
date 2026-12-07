
# SIMPLE TO-DO LIST APPLICATION

tasks = []

while True:

    print("\n===== TO-DO LIST =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Mark Task as Completed")
    print("5. Exit")

    choice = input("Choose an option: ")

    if choice == "1":

        task = input("Enter your task: ")
        tasks.append({"task": task, "completed": False})

        print("Task added successfully!")

    elif choice == "2":

        print("\nYour Tasks:")

        if not tasks:
            print("No tasks available.")

        for i, task in enumerate(tasks, start=1):

            status = "Completed" if task["completed"] else "Pending"

            print(f"{i}. {task['task']} - {status}")

    elif choice == "3":

        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task['task']}")

        try:
            number = int(input("Enter task number to delete: "))

            if 1 <= number <= len(tasks):
                tasks.pop(number - 1)
                print("Task deleted!")
            else:
                print("Invalid task number.")

        except ValueError:
            print("Enter a valid number.")

    elif choice == "4":

        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task['task']}")

        try:
            number = int(input("Enter task number to complete: "))

            if 1 <= number <= len(tasks):
                tasks[number - 1]["completed"] = True
                print("Task marked as completed!")
            else:
                print("Invalid task number.")

        except ValueError:
            print("Enter a valid number.")

    elif choice == "5":

        print("Goodbye!")
        break

    else:
        print("Invalid choice. Try again.")

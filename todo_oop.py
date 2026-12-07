
# TO-DO LIST USING OBJECT-ORIENTED PROGRAMMING

class ToDoList:

    # Constructor
    def __init__(self):
        self.tasks = []

    # Add task
    def add_task(self, task_name):

        task = {
            "task": task_name,
            "completed": False
        }

        self.tasks.append(task)

        print("Task added successfully!")

    # View tasks
    def view_tasks(self):

        if not self.tasks:
            print("No tasks available.")
            return

        for i, task in enumerate(self.tasks, start=1):

            status = "Completed" if task["completed"] else "Pending"

            print(f"{i}. {task['task']} - {status}")

    # Delete task
    def delete_task(self, number):

        if 1 <= number <= len(self.tasks):

            self.tasks.pop(number - 1)

            print("Task deleted successfully!")

        else:
            print("Invalid task number.")

    # Complete task
    def complete_task(self, number):

        if 1 <= number <= len(self.tasks):

            self.tasks[number - 1]["completed"] = True

            print("Task completed!")

        else:
            print("Invalid task number.")


# Create an object
my_tasks = ToDoList()


# Main program
while True:

    print("\n===== OOP TO-DO LIST =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Complete Task")
    print("5. Exit")

    choice = input("Choose an option: ")

    if choice == "1":

        task = input("Enter task: ")
        my_tasks.add_task(task)

    elif choice == "2":

        my_tasks.view_tasks()

    elif choice == "3":

        my_tasks.view_tasks()

        try:
            number = int(input("Enter task number: "))
            my_tasks.delete_task(number)
        except ValueError:
            print("Enter a valid number.")

    elif choice == "4":

        my_tasks.view_tasks()

        try:
            number = int(input("Enter task number: "))
            my_tasks.complete_task(number)
        except ValueError:
            print("Enter a valid number.")

    elif choice == "5":

        print("Goodbye!")
        break

    else:
        print("Invalid option.")

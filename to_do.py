class Task:
    def __init__(self, description):
        self.description = description
        self.status = False


class ToDoList:
    def __init__(self):
        self.todo = []

    def add_to_list(self, task_name):
        self.todo.append(Task(task_name))
        print("\tYour task was added successfully!")

    def view_list(self):
        print("Tasks:")
        for i, task in enumerate(self.todo, start=1):
            status_msg = " (This task is already completed!)" if task.status else ""
            print(f"{i}.) {task.description}{status_msg}")

    def mark(self, index):
        if 1 <= index <= len(self.todo):
            self.todo[index - 1].status = True
            print("Task marked as completed.")
        else:
            print("Invalid index!!")

    def remove(self, index):
        if 1 <= index <= len(self.todo):
            self.todo.pop(index - 1)
            print("Task deleted.")
        else:
            print("Invalid index!!")


def main():
    todoID = ToDoList()

    while True:
        print("\nMenu:")
        print("1. Add Task")
        print("2. Mark Task as Completed")
        print("3. Display Tasks")
        print("4. Delete Task")
        print("5. Exit")

        option = input("Enter your choice: ")

        if option == "1":
            details = input("Enter task description: ")
            todoID.add_to_list(details)

        elif option == "2":
            taskIndex = int(input("Enter task index to mark as completed: "))
            todoID.mark(taskIndex)

        elif option == "3":
            todoID.view_list()

        elif option == "4":
            taskIndex = int(input("Enter task index to remove: "))
            todoID.remove(taskIndex)

        elif option == "5":
            print("Exiting from program.")
            break

        else:
            print("Invalid choice of operation. Please choose from the above options.")


if __name__ == "__main__":
    main()

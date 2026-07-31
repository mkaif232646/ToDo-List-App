from todo import add_task, view_tasks, complete_task, delete_task

while True:
    print("\n========== TO-DO LIST ==========")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Completed")
    print("4. Delete Task")
    print("5. Exit")

    choice = input("\nEnter your choice (1-5): ")

    if choice == "1":
        task = input("Enter task: ")
        add_task(task)

    elif choice == "2":
        view_tasks()

    elif choice == "3":
        view_tasks()
        try:
            task_no = int(input("Enter task number to mark as completed: "))
            complete_task(task_no - 1)
        except ValueError:
            print("Please enter a valid number.")

    elif choice == "4":
        view_tasks()
        try:
            task_no = int(input("Enter task number to delete: "))
            delete_task(task_no - 1)
        except ValueError:
            print("Please enter a valid number.")

    elif choice == "5":
        print("\nThank you for using the To-Do List App!")
        break

    else:
        print("Invalid choice! Please enter a number between 1 and 5.")
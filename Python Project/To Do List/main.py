from tasks import view_tasks, add_task, remove_task, exit_program

while True:
    print("\nTo-Do List Application")
    print("1. Show Tasks")
    print("2. Add Task")
    print("3. Remove Task")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        # show tasks
        print("Showing tasks...")
        view_tasks()
        
    elif choice == "2":
        # add task
        print("Adding task...")
        task = input("Enter the task: ")
        add_task(task)
        
    elif choice == "3":
        # remove task
        print("Removing task...")
        task = input("Enter the task to remove: ")
        remove_task(task)
        
    elif choice == "4":
        # exit
        print("Exiting the program...")
        exit_program()
        
    else:
        print("Invalid choice. Please try again.")


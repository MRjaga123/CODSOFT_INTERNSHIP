from Database import tasks_List

# 1. View Tasks
def view_tasks():
    load_tasks()
    print("\nTasks:")
    if len(tasks_List) == 0:
        print("\nNo tasks available.\n")
    else:
        print("\nTasks List:")
        for i, task in enumerate(tasks_List,start=1):
            print(f"{i}. {task}")
        print()

# 2. Add Task
def add_task(task):
    tasks_List.append(task)
    save_tasks()
    print(f"Task '{task}' added successfully.")

# 3. Remove Task
def remove_task(task):
    tasks_List.remove(task)
    save_tasks()
    print(f"Task '{task}' removed successfully.")
    
# 4. Exit
def exit_program():
    exit()

# 5. Save tasks to file
def save_tasks():
    with open("tasks.txt", "w") as file:
        for task in tasks_List:
            file.write(task + "\n")

# 6. Load tasks from file
def load_tasks():    
    try:
        with open("tasks.txt", "r") as file:
            for line in file:
                tasks_List.append(line.strip())
    except FileNotFoundError:
        pass
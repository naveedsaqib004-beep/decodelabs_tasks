tasks = []

while True:
    print("\n--- Task Manager ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Exit")
    
    choice = input("Enter choice (1-3): ")
    
    if choice == "1":
        task = input("Enter task: ")
        tasks.append(task)
        print(f"Task added: {task}")
    
    elif choice == "2":
        if not tasks:
            print("No tasks yet!")
        else:
            print("\nYour Tasks:")
            for i, t in enumerate(tasks, start=1):
                print(f"{i}. {t}")
    
    elif choice == "3":
        print("Exiting... Bye!")
        break
    
    else:
        print("Invalid choice, try again.")

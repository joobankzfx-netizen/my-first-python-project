# My To-Do App - by Jonathan
tasks = []

print("Welcome to Jonathan's To-Do App")

while True:
    print("\n1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Exit")
    
    choice = input("Choose 1-4: ")
    
    if choice == "1":
        task = input("Enter your task: ")
        tasks.append(task)
        print("Task added!")
    
    elif choice == "2":
        if len(tasks) == 0:
            print("No tasks yet!")
        else:
            print("\nYour Tasks:")
            for i, t in enumerate(tasks, 1):
                print(f"{i}. {t}")
    
    elif choice == "3":
        if len(tasks) == 0:
            print("No tasks to delete!")
        else:
            num = int(input("Enter task number to delete: "))
            if 1 <= num <= len(tasks):
                removed = tasks.pop(num - 1)
                print(f"Deleted: {removed}")
            else:
                print("Invalid number!")
    
    elif choice == "4":
        print("Goodbye! Keep working hard!")
        break
    
    else:
        print("Please choose 1-4")

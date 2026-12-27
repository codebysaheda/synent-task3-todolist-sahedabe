def main():
    tasks = []
    while True:
        print("\n1. Add  2. Delete  3. View  4. Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            task = input("Task: ").strip()
            if task:
                tasks.append(task)
                print("Task added.")
            else:
                print("Task cannot be empty.")
        elif choice == "2":
            if not tasks:
                print("No tasks to delete.")
                continue
            for i, task in enumerate(tasks, 1):
                print(f"{i}. {task}")
            try:
                index = int(input("Task number: "))
                if 1 <= index <= len(tasks):
                    print("Deleted:", tasks.pop(index - 1))
                else:
                    print("Invalid task number.")
            except ValueError:
                print("Enter a number.")
        elif choice == "3":
            if not tasks:
                print("No tasks yet.")
            for i, task in enumerate(tasks, 1):
                print(f"{i}. {task}")
        elif choice == "4":
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()

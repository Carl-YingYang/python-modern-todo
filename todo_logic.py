def main():
    # 1. STORAGE (List)
    tasks = [] 

    print("--- TERMINAL TO-DO LIST ---")

    # 2. MENU LOOP
    while True:
        print("\nOPTIONS:")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Delete Task")
        print("4. Exit")
        
        choice = input("Enter choice (1-4): ")

        # --- CREATE (Add) ---
        if choice == '1':
            task = input("Enter task description: ")
            tasks.append(task) # Adds to the end of the list
            print(f"Task '{task}' added!")

        # --- READ (View) ---
        elif choice == '2':
            print("\n--- YOUR TASKS ---")
            if not tasks:
                print("(List is empty)")
            else:
                # Enumerate gives us both index (i) and value (t)
                for i, t in enumerate(tasks, 1):
                    print(f"{i}. {t}")

        # --- DELETE ---
        elif choice == '3':
            # Show list first so they know the number
            print("\n--- DELETE TASK ---")
            for i, t in enumerate(tasks, 1):
                print(f"{i}. {t}")
            
            try:
                task_num = int(input("Enter number to delete: "))
                if 1 <= task_num <= len(tasks):
                    # Adjust for 0-based indexing (User sees 1, Python sees 0)
                    removed = tasks.pop(task_num - 1)
                    print(f"Removed: {removed}")
                else:
                    print("Invalid number.")
            except ValueError:
                print("Please enter a valid number.")

        # --- EXIT ---
        elif choice == '4':
            print("Goodbye! Stay productive.")
            break
        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    main()
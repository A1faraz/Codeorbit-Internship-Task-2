tasks = []

def add_task():
    task=input("Enter your task :")
    tasks.append(task)
    print("Task added succesfully ")

def view_tasks():
    if len(tasks) == 0:
        print(" list is empty ")
    else:
        print("Your to do list ")
        for i,task in enumerate(tasks, start=1):
            print(f"{i},{tasks}")

def remove_tasks():
    view_tasks()

    if len(tasks) == 0:
        return

    try:
     task_number = int(input("\nEnter task number to remove: "))

     if 1 <= task_number <= len(tasks):
        removed = tasks.pop(task_number - 1 )
        print(f"'{removed}' removed succesfully!")
     else:
      print("Invelid task number !")

    except ValueError:
       print("please enter a valid number ")

def save_tasks():
    with open("tasks.txt", "w") as file:
        for task in tasks:
            file.write(task + "\n")

    print("Tasks saved successfully!")  
    
def main():
    while True:
        print("\n====== TO-DO LIST APP ======")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Remove Task")
        print("4. Save Tasks")
        print("5. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_task()

        elif choice == "2":
            view_tasks()

        elif choice == "3":
            remove_task()

        elif choice == "4":
            save_tasks()

        elif choice == "5":
            print("Thank you for using To-Do List App!")
            break

        else:
            print("Invalid choice! Please try again.")

main()
       
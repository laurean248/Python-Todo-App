task=[]

def show_menu():
    print("1.Add Task")
    print("2.View Task")
    print("3.Delete Task")
    print("4.Exit")

def add_task():
    task_name = input("Enter task name:")
    task.append(task_name)

def view_task():
    if len(task)==0:
        print("No task is available")
    else:
        for i in range(len(task)):
            print(f"{i+1}. {task[i]}")

def delete_task():
    view_task()
    if len(task)==0:
        return
    task_index = int(input("Enter the task number to delete:"))
    if task_index < 1 or task_index > len(task):
        print("Invalid task number")
    else:
        task.pop(task_index-1)
        print("Task deleted")

def main():
    while True:
        show_menu()
        choice = input ("Enter your choice: ")
        if choice == '1':
            add_task()
        elif choice == '2':
            view_task()
        elif choice == '3':
            delete_task()
        elif choice == '4':
            print("Exit")
            break
    
if __name__ == "__main__":
    main()


from task_manager import get_all_tasks

def view_tasks():
    """
    List all tasks with their status.
    """
    tasks = get_all_tasks()
    if not tasks:
        print("No tasks in the list.")
        return

    print("Current tasks:")
    for task in tasks:
        status = "Completed" if task['completed'] else "Incomplete"
        print(f"ID: {task['id']}")
        print(f"  Title: {task['title']}")
        print(f"  Description: {task['description']}")
        print(f"  Status: {status}")
        print()

if __name__ == "__main__":
    view_tasks()
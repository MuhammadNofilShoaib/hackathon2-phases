from task_manager import add_task_to_store, get_all_tasks

def add_task(title: str, description: str):
    """
    Add a new task to the in-memory todo list with a title and description.

    Args:
        title (str): The title of the task
        description (str): The description of the task
    """
    task = add_task_to_store(title, description)
    print(f"Task added successfully! ID: {task['id']}")
    print(f"Title: {task['title']}")
    print(f"Description: {task['description']}")

    # Display updated task list
    print("\nUpdated task list:")
    view_tasks()

def view_tasks():
    """Display all tasks with their status."""
    tasks = get_all_tasks()
    if not tasks:
        print("No tasks in the list.")
        return

    print("Current tasks:")
    for task in tasks:
        status = "Completed" if task['completed'] else "Incomplete"
        print(f"ID: {task['id']}, Title: {task['title']}, Description: {task['description']}, Status: {status}")

if __name__ == "__main__":
    # Example usage
    add_task("Sample Task", "This is a sample task description")
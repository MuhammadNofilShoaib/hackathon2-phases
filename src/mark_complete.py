from task_manager import mark_task_complete, get_all_tasks, get_task_by_id

def mark_complete(task_id: str, completed: bool = True):
    """
    Toggle a task as complete or incomplete by ID.

    Args:
        task_id (str): The ID of the task to update
        completed (bool): Whether the task is completed (default True)
    """
    # Check if task exists
    task = get_task_by_id(task_id)
    if not task:
        print(f"Task with ID {task_id} not found!")
        return

    success = mark_task_complete(task_id, completed)
    if success:
        status = "completed" if completed else "incomplete"
        print(f"Task with ID {task_id} marked as {status} successfully!")
    else:
        print(f"Failed to update completion status for task with ID {task_id}")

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
    # Example usage would require a task ID
    print("Mark complete function ready. Call mark_complete(task_id, completed) with valid parameters.")
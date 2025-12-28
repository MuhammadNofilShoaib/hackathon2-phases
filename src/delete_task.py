from task_manager import delete_task_from_store, get_all_tasks

def delete_task(task_id: str):
    """
    Remove a task from the in-memory todo list by ID.

    Args:
        task_id (str): The ID of the task to delete
    """
    success = delete_task_from_store(task_id)
    if success:
        print(f"Task with ID {task_id} deleted successfully!")
    else:
        print(f"Task with ID {task_id} not found!")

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
    print("Delete task function ready. Call delete_task(task_id) with a valid task ID.")
from task_manager import update_task_in_store, get_all_tasks, get_task_by_id

def update_task(task_id: str, new_title: str = None, new_description: str = None):
    """
    Update the title or description of an existing task by ID.

    Args:
        task_id (str): The ID of the task to update
        new_title (str, optional): The new title for the task
        new_description (str, optional): The new description for the task
    """
    # Check if task exists
    task = get_task_by_id(task_id)
    if not task:
        print(f"Task with ID {task_id} not found!")
        return

    success = update_task_in_store(task_id, new_title, new_description)
    if success:
        print(f"Task with ID {task_id} updated successfully!")
        # Get updated task to show new values
        updated_task = get_task_by_id(task_id)
        print(f"New Title: {updated_task['title']}")
        print(f"New Description: {updated_task['description']}")
    else:
        print(f"Failed to update task with ID {task_id}")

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
    print("Update task function ready. Call update_task(task_id, new_title, new_description) with valid parameters.")
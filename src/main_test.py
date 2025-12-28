from add_task import add_task
from delete_task import delete_task
from update_task import update_task
from view_tasks import view_tasks
from mark_complete import mark_complete

def main():
    print("=== Task Management System Test ===\n")

    # Add some tasks
    print("1. Adding tasks...")
    task1_id = add_task_and_get_id("Buy groceries", "Milk, bread, eggs, fruits")
    task2_id = add_task_and_get_id("Finish project", "Complete the coding assignment")
    task3_id = add_task_and_get_id("Exercise", "Go for a 30-minute run")

    print("\n2. Viewing all tasks...")
    view_tasks()

    print(f"\n3. Updating task {task2_id[:8]}...")
    update_task(task2_id, "Complete Python project", "Finish the Python task management system")

    print(f"\n4. Marking task {task1_id[:8]} as complete...")
    mark_complete(task1_id)

    print(f"\n5. Marking task {task3_id[:8]} as complete...")
    mark_complete(task3_id)

    print("\n6. Final task list...")
    view_tasks()

    print(f"\n7. Deleting task {task2_id[:8]}...")
    delete_task(task2_id)

    print("\n8. Final task list after deletion...")
    view_tasks()

def add_task_and_get_id(title, description):
    """Helper function to add a task and return its ID"""
    from task_manager import add_task_to_store
    task = add_task_to_store(title, description)
    print(f"Task added successfully! ID: {task['id'][:8]}")
    print(f"Title: {task['title']}")
    print(f"Description: {task['description']}\n")
    return task['id']

if __name__ == "__main__":
    main()
import uuid
from typing import List, Dict, Optional

# In-memory storage for tasks
tasks: List[Dict] = []

def get_all_tasks() -> List[Dict]:
    """Return all tasks in the system."""
    return tasks

def get_task_by_id(task_id: str) -> Optional[Dict]:
    """Find and return a task by its ID."""
    for task in tasks:
        if task['id'] == task_id:
            return task
    return None

def add_task_to_store(title: str, description: str) -> Dict:
    """Add a new task to the in-memory store."""
    task_id = str(uuid.uuid4())
    task = {
        'id': task_id,
        'title': title,
        'description': description,
        'completed': False
    }
    tasks.append(task)
    return task

def delete_task_from_store(task_id: str) -> bool:
    """Delete a task from the in-memory store by ID."""
    global tasks
    initial_length = len(tasks)
    tasks = [task for task in tasks if task['id'] != task_id]
    return len(tasks) != initial_length

def update_task_in_store(task_id: str, new_title: Optional[str] = None, new_description: Optional[str] = None) -> bool:
    """Update a task in the in-memory store."""
    for task in tasks:
        if task['id'] == task_id:
            if new_title is not None:
                task['title'] = new_title
            if new_description is not None:
                task['description'] = new_description
            return True
    return False

def mark_task_complete(task_id: str, completed: bool = True) -> bool:
    """Mark a task as complete or incomplete."""
    for task in tasks:
        if task['id'] == task_id:
            task['completed'] = completed
            return True
    return False
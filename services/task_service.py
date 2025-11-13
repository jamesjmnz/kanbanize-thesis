from .base_service import load_data, save_data
import uuid

def create_task(category_id, status, title, note, priority, date):
    new_id = uuid.uuid4()
    data = load_data()
    new_task = {
        "id": str(new_id),
        "title": title,
        "note": note,
        "priority": priority,
        "due_date": date
    }

    data[category_id][status].append(new_task)
    save_data(data)

    return new_task

def delete_task(category_id: str, status: str, task_id: int):
    data = load_data()

    data[category_id][status] = [
      task for task in data[category_id][status] if task["id"] != task_id
    ]

    save_data(data)

def update_task(task_id, title, note, priority, due_date, category_id, status):
    data = load_data()
    tasks = data[category_id][status]

    for t in tasks:
        if t["id"] == task_id:
            t["title"] = title
            t["note"] = note
            t["priority"] = priority
            t["due_date"] = due_date
            break

    save_data(data)

def move_task(category_id, from_status, to_status, task_id):
    data = load_data()
    tasks = data[category_id][from_status]

    task = next((t for t in tasks if t["id"] == task_id), None)
    if not task:
        return
    
    data[category_id][from_status] = [t for t in tasks if t["id"] != task_id]
    data[category_id][to_status].append(task)

    save_data(data)

def erase_all_task(category_id, status):
    data = load_data()
    data[category_id][status] = []

    save_data(data)
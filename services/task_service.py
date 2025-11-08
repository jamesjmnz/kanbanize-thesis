from .base_service import load_data, save_data
import uuid

def create_task(genre, category, title, note, priority, date):
    new_id = uuid.uuid4()
    data = load_data()
    new_task = {
        "id": str(new_id),
        "title": title,
        "note": note,
        "priority": priority,
        "due_date": date
    }

    data[genre][category].append(new_task)
    save_data(data)

    return new_task

def delete_task(genre: str, category: str, task_id: int):
    data = load_data()

    data[genre][category] = [
      task for task in data[genre][category] if task["id"] != task_id
    ]

    save_data(data)

def update_task(task_id, title, note, priority, due_date, section_name, genre):
    data = load_data()
    tasks = data[section_name][genre]

    for t in tasks:
        if t["id"] == task_id:
            t["title"] = title
            t["note"] = note
            t["priority"] = priority
            t["due_date"] = due_date
            break

    save_data(data)

def move_task(genre_id, from_category, to_category, task_id):
    data = load_data()
    tasks = data[genre_id][from_category]

    task = next((t for t in tasks if t["id"] == task_id), None)
    if not task:
        return
    
    data[genre_id][from_category] = [t for t in tasks if t["id"] != task_id]
    data[genre_id][to_category].append(task)

    save_data(data)

def erase_all_task(genre_id, category):
    data = load_data()
    data[genre_id][category] = []

    save_data(data)
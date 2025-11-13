from .base_service import load_data, save_data

DEFAULT_STATUSES = ["Backlog", "To Do", "In Progress", "Waiting", "Done"]


def add_category(category_id, title, emoji):
    data = load_data()

    values = {
        "title": title,
        "emoji": emoji,
    }

    for status in DEFAULT_STATUSES:
        values[status] = []

    data[str(category_id)] = values

    save_data(data)


def edit_category(category_id, emoji, title):
    data = load_data()

    if category_id in data:
        data[category_id]["emoji"] = emoji
        data[category_id]["title"] = title

    save_data(data)


def delete_category(category_id):
    data = load_data()

    if category_id in data:
        del data[category_id]

    save_data(data)

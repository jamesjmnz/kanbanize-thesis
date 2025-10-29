from .base_service import load_data, save_data

def add_genre(id, title, emoji):
    data = load_data()

    values = {
        "title": title,
        "emoji": emoji,
        "Backlog": [],
        "To-Do": [],
        "In Progress": [],
        "Waiting": [],
        "Done": []
    }

    data[str(id)] = values

    save_data(data)

def edit_genre(genre_id, emoji, title):
    data = load_data()

    if genre_id in data:
        data[genre_id]["emoji"] = emoji
        data[genre_id]["title"] = title
        

    save_data(data)

def delete_genre(genre_id):
    data = load_data()

    if genre_id in data:
        del data[genre_id]
    
    save_data(data)

def sort_kanban(app, genre_id):
    app.sort_active = app.sort_options.get()
    app.kanban_manager.load_kanban(genre_id, app.sort_active)

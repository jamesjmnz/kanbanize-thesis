def sort_kanban(app, category_id):
    app.sort_active = app.sort_options.get()
    app.sort_prio_active = app.sort_prio_options.get()
    app.search_entry_active = app.search_entry.get()
    app.kanban_manager.load_kanban(category_id, app.sort_active, app.sort_prio_active, app.search_entry_active)

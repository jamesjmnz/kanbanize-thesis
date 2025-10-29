from modals.add_task_modal import AddTaskModal
from modals.edit_task_modal import EditTaskModal
from services.task_service import delete_task, move_task, erase_all_task

def open_add_modal(app, genre_id, category):
        AddTaskModal(app, genre_id, category, on_add=lambda: app.kanban_manager.load_kanban(genre_id), render_count=app.kanban_manager.build_sidebar )
      
def open_edit_modal(app, task_id, title, note, priority, due_date, genre_id, category):
        EditTaskModal(app, task_id, title, note, priority, due_date, genre_id, category, on_add=lambda: (app.kanban_manager.load_kanban(genre_id), app.kanban_manager.build_sidebar()))
    
def delete_task_final(app, genre_id, category, task_id):
        delete_task(genre_id, category, task_id)
        app.kanban_manager.load_kanban(genre_id)
        app.kanban_manager.build_sidebar()

def move_task_final(app, genre_id, from_category, to_category, task_id):
        move_task(genre_id, from_category, to_category, task_id)
        app.kanban_manager.load_kanban(genre_id)
    
def delete_all_task(app, genre_id, category):
        erase_all_task(genre_id, category)
        app.kanban_manager.load_kanban(genre_id)
        app.kanban_manager.build_sidebar()
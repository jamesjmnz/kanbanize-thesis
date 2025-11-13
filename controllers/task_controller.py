from modals.add_task_modal import AddTaskModal
from modals.edit_task_modal import EditTaskModal
from services.task_service import delete_task, move_task, erase_all_task

def open_add_modal(app, category_id, status):
    AddTaskModal(app, category_id, status, on_add=lambda: app.kanban_manager.load_kanban(category_id), render_count=app.kanban_manager.build_sidebar)

def open_edit_modal(app, task_id, title, note, priority, due_date, category_id, status):
    EditTaskModal(
        app,
        task_id,
        title,
        note,
        priority,
        due_date,
        category_id,
        status,
        on_add=lambda: (app.kanban_manager.load_kanban(category_id), app.kanban_manager.build_sidebar()),
    )

def delete_task_final(app, category_id, status, task_id):
    delete_task(category_id, status, task_id)
    app.kanban_manager.load_kanban(category_id)
    app.kanban_manager.build_sidebar()

def move_task_final(app, category_id, from_status, to_status, task_id):
    move_task(category_id, from_status, to_status, task_id)
    app.kanban_manager.load_kanban(category_id)

def delete_all_task(app, category_id, status):
    erase_all_task(category_id, status)
    app.kanban_manager.load_kanban(category_id, app.sort_active, app.sort_prio_active)
    app.kanban_manager.build_sidebar()
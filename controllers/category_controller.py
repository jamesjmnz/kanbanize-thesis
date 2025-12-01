from modals.add_category_modal import AddCategoryModal
from modals.edit_category_modal import EditCategoryModal
from CTkMessagebox import CTkMessagebox
from services.category_service import delete_category
from controllers.view_controller import set_active_creator, refresh_header, set_active

def open_add_category(app):
    AddCategoryModal(app, set_active_creator)

def open_edit_category(app, category_id, emoji, category_title):
    EditCategoryModal(app, category_id, emoji, category_title, refresh_header=lambda: refresh_header(app), on_add=app.kanban_manager.build_sidebar)

def delete_category_final(app, category_id):
    msg = CTkMessagebox(
        title="Delete Category",
        message="Are you sure you want to delete this category? All of its tasks will be removed.",
        icon="warning",
        option_1="Cancel",
        option_2="No",
        option_3="Yes",
    )

    if msg.get() == "Yes":
        delete_category(category_id)
        from services.base_service import load_data
        app.kanban_data = load_data()

        if not app.kanban_data:
            app.active_section = None
            app.active_data = {"emoji": "📝", "title": "No Data Available"}
            if app.emoji_label is not None:
                app.emoji_label.configure(text="📝")
            app.title_label.configure(text="No Data Available")
            app.default_category_id = None
            app.header_filters.grid_remove()
            app.update_header_buttons()
            app.kanban_manager.build_sidebar()
            app.kanban_manager.load_kanban(None)
        else:
            app.default_category_id = next(iter(app.kanban_data))
            set_active(app, app.default_category_id)

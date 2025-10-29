from modals.add_genre_modal import AddGenre
from modals.edit_genre_modal import EditGenreModal
from CTkMessagebox import CTkMessagebox
from services.genre_service import delete_genre
from controllers.view_controller import set_active_creator, refresh_header, set_active

def open_add_genre(app):
        AddGenre(app, set_active_creator)

def open_edit_genre(app, genre_id, emoji, genre):
        EditGenreModal(app, genre_id, emoji, genre, refresh_header=lambda: refresh_header(app), on_add = app.kanban_manager.build_sidebar)

def delete_genre_final(app, genre_id):
        msg = CTkMessagebox(title="Are you sure you want to delete?", message="All the tasks on this genre will be deleted.", icon="warning", option_1="Cancel", option_2="No", option_3="Yes")

        if msg.get() == "Yes":
                delete_genre(genre_id)
                # Check if there's any data left after deletion
                from services.base_service import load_data
                app.kanban_data = load_data()
                
                if not app.kanban_data:
                    # No data left - show empty state
                    app.active_section = None
                    app.active_data = {"emoji": "📝", "title": "No Data Available"}
                    app.emoji_label.configure(text="📝")
                    app.title_label.configure(text="No Data Available")
                    app.changetofirst = None
                    app.header_filters.grid_remove()
                    app.update_header_buttons()
                    app.kanban_manager.build_sidebar()
                    app.kanban_manager.load_kanban(None)
                else:
                    # There's still data - set active to first genre
                    set_active(app, app.changetofirst)

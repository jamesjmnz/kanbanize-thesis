from services.base_service import load_data
from customtkinter import CTkFrame, CTkLabel

def refresh_header(app):
    app.kanban_data = load_data()
    current = app.kanban_data[app.active_section]
    new_emoji = current.get("emoji", "")
    app.title_label.configure(text=current.get("title"))
    
    # Handle emoji - show/hide or update
    if new_emoji:
        if app.emoji_label is None:
            # Need to create emoji frame if it doesn't exist
            app.emoji_frame = CTkFrame(app.title_emoji_frame, fg_color="#3E3D44")
            app.emoji_frame.grid(row=0, column=0, sticky="w")
            app.emoji_label = CTkLabel(app.emoji_frame, corner_radius=6, text=new_emoji, font=("Arial", 40))
            app.emoji_label.pack(padx=5, pady=5)
            app.title_label.grid(row=0, column=1, sticky="w", padx=10)
        else:
            app.emoji_label.configure(text=new_emoji)
    else:
        if app.emoji_label is not None:
            # Remove emoji frame if emoji is removed
            app.emoji_frame.destroy()
            app.emoji_frame = None
            app.emoji_label = None
            app.title_label.grid(row=0, column=0, sticky="w", padx=0)

def set_active(app, category_id):
    if app.active_section == category_id:
        return
    app.active_section = category_id
    search_entry = app.search_entry.get()
    refresh_header(app)
    app.kanban_manager.load_kanban(category_id, app.sort_active, app.sort_prio_active, search_entry)
    app.kanban_manager.build_sidebar()

def set_active_creator(app, category_id):
    if app.master.active_section == category_id:
        return
    app.master.active_section = category_id
    refresh_header(app.master)
    app.master.kanban_manager.load_kanban(category_id)
    app.master.kanban_manager.build_sidebar()
    app.master.update_header_buttons()
    app.master.create_header_buttons()


def clear_main_view(app):
    app.header.grid_remove()
    app.home_view.grid_remove()
    app.kanban_view.grid_remove()
    app.pomodoro_view.grid_remove()
    app.right_sidebar.grid_forget()
    app.sidebar.configure(width=100)
    app.left_side_widget()

def show_home(app):
    if app.active_view == "home":
        return
    app.active_view = "home"
    clear_main_view(app)
    app.sidebar.configure(width=100)
    app.home_view.grid()
    app.home_manager.load_home()

def show_pomodoro(app):
    if app.active_view == "pomodoro":
        return
    app.active_view = "pomodoro"
    clear_main_view(app)
    app.pomodoro_view.grid()
    app.timer_frame.pack_forget()

def show_kanban(app):
    if app.active_view == "kanban":
        return
    app.active_view = "kanban"
    clear_main_view(app)
    app.header.grid()
    app.sidebar.configure(width=300)
    app.right_sidebar.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)
    app.kanban_view.grid()
    app.kanban_manager.build_sidebar()
    app.kanban_manager.load_kanban(app.active_section)
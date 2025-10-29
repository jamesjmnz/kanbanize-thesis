from services.base_service import load_data

def refresh_header(app): #integrated with set_active
        app.kanban_data = load_data()
        current = app.kanban_data[app.active_section]
        app.emoji_label.configure(text=current.get("emoji"))
        app.title_label.configure(text=current.get("title"))

def set_active(app, genre_id): #thanos
        if app.active_section == genre_id:
                return
        app.active_section = genre_id
        refresh_header(app)
        app.kanban_manager.load_kanban(genre_id, app.sort_active)
        app.kanban_manager.build_sidebar()

def set_active_creator(app, genre_id): #thanos
        print(genre_id)
        if app.master.active_section == genre_id:
            return
        app.master.active_section = genre_id
        refresh_header(app.master)
        app.master.kanban_manager.load_kanban(genre_id, app.master.sort_active)
        app.master.kanban_manager.build_sidebar()
        # Update header buttons to show edit/delete
        app.master.update_header_buttons()

#FOR TAB SWITCHING NA TO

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
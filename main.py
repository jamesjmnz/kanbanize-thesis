
from customtkinter import *
from PIL import Image
from views.home_view import HomeView
from views.kanban_view import KanbanView
from views.pomodoro_view import PomodoroView
from controllers.category_controller import open_edit_category, delete_category_final
from controllers.sort_controller import sort_kanban
from controllers.view_controller import show_pomodoro, show_kanban, show_home
from services.base_service import load_data
from modals.info_modal import InfoModal


class Todo(CTk):
    def __init__(self):
        super().__init__()
        self.title("Kanbanize")
        self.geometry("1920x1080")
        self.state("zoomed")
        set_default_color_theme("custom_theme.json")
        self.configure(fg_color="#1a191e")
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(1, weight=1)
        self.load_initial_data()
        self.resizable(False, False)
        self.create_header()
        self.create_sidebar()
        self.create_views()
        self.initialize_manager()
        self.load_initial_view()
        self.update_header_buttons()

      
    def load_initial_data(self):
        self.kanban_data = load_data()
        self.active_view = "home"

        if not self.kanban_data:
            self.active_section = None
            self.active_data = {"emoji": "📝", "title": "No Data Available"}
            self.default_category_id = None
        else:
            category_ids = list(self.kanban_data.keys())
            first_category_id = category_ids[0]
            self.default_category_id = first_category_id
            first_category_data = self.kanban_data[first_category_id]
            self.active_section = first_category_id
            self.active_data = first_category_data

    def create_header(self):
        self.header = CTkFrame(self, fg_color="transparent", height=150)
        self.header.grid(row=0, column=1, sticky="ew", padx=(60, 110), pady=10)
        self.header.grid_columnconfigure(0, weight=0)
        self.header.grid_columnconfigure(1, weight=1)
        self.header.grid_propagate(False)

        self.create_header_title()
        self.header.grid_remove()

    def create_header_title(self):
        self.title_emoji_frame = CTkFrame(self.header, fg_color="transparent")
        self.title_emoji_frame.grid(row=0, column=0, sticky="w", pady=(20,0), padx=(10,0))
        self.title_emoji_frame.grid_columnconfigure(1, weight=1)
        self.emoji = self.active_data.get("emoji", "")
        if self.emoji:
            self.emoji_frame = CTkFrame(self.title_emoji_frame, fg_color="#3E3D44")
            self.emoji_frame.grid(row=0, column=0, sticky="w")
            self.emoji_label = CTkLabel(self.emoji_frame, corner_radius=6, text=self.emoji, font=("Arial", 40))
            self.emoji_label.pack(padx=5, pady=5)
            self.title_label = CTkLabel(self.title_emoji_frame, text=self.active_data.get("title", ""), font=("Poppins", 28, "bold"))
            self.title_label.grid(row=0, column=1, sticky="w", padx=10)
        else:
            self.emoji_frame = None
            self.emoji_label = None
            self.title_label = CTkLabel(self.title_emoji_frame, text=self.active_data.get("title", ""), font=("Poppins", 28, "bold"))
            self.title_label.grid(row=0, column=0, sticky="w", padx=0)

     



        self.load_icons()
        if self.kanban_data:
            self.create_header_buttons()

        self.pomodoro_frame2 = CTkFrame(self.header, fg_color="transparent")
        self.pomodoro_frame2.grid(row=0, column=1, sticky="e", pady=(20,0))
        self.pomodoro_label2 = CTkLabel(self.pomodoro_frame2, text="", font=("Poppins", 14))
        self.pomodoro_label2.grid(row=0, column=0, sticky="w", padx=4, pady=2.5)
        self.pomodoro_frame2.grid_remove()

    def load_icons(self):
        self.delete_logo = CTkImage(light_image=Image.open("assets/delete_icon.png"), dark_image=Image.open("assets/delete_icon.png"), size=(14,14))
        self.edit_logo = CTkImage(light_image=Image.open("assets/edit_icon.png"), size=(12,12))

    def create_header_buttons(self):
        self.header_filters = CTkFrame(self.header, fg_color="transparent")
        self.header_filters.grid(row=1, column=0, sticky="w", pady=(15,10), padx=15)

        self.sort_frame = CTkFrame(self.header_filters, fg_color="transparent")
        self.sort_frame.grid(row=0, column=0, sticky="w", padx=(0, 50))
        sort_label = CTkLabel(self.sort_frame, text="Sort by: ", font=("Poppins", 16))
        sort_label.grid(row=0, column=0, sticky="w", padx=(0,10))
        sort_values = ["Default", "Date ↑", "Date ↓", "Priority ↓", "Priority ↑"]
        self.sort_active = "Default"
        self.sort_options = CTkComboBox(self.sort_frame, values=sort_values, command=lambda value: sort_kanban(self, self.active_section))
        self.sort_options.set("Default")
        self.sort_options.grid(row=0, column=1, sticky='w', padx=0)
       


        self.sort_prio_frame = CTkFrame(self.header_filters, fg_color="transparent")
        self.sort_prio_frame.grid(row=0, column=1 ,sticky="w", padx=(0,50))
        sort_prio_label = CTkLabel(self.sort_prio_frame, text="Sort by Priority:",font=("Poppins", 16))
        sort_prio_label.grid(row=0, column=0, sticky="w", padx=(0,10))
        sort_prio_values = ["Default", "low", "medium", "high"]
        self.sort_prio_options = CTkComboBox(self.sort_prio_frame, values=sort_prio_values, command=lambda v: sort_kanban(self, self.active_section))
        self.sort_prio_active = "Default"
        self.sort_prio_options.set("Default")
        self.sort_prio_options.grid(row=0, column=1, sticky="w")

        self.search_frame = CTkFrame(self.header_filters, fg_color="transparent")
        self.search_frame.grid(row=0, column=2, sticky="w", padx=(0,50))
        search_label = CTkLabel(self.search_frame, text="Search Task:", font=("Poppins", 16))
        search_label.grid(row=0, column=0, sticky="w", padx=(0,10 ))
        self.search_entry = CTkEntry(self.search_frame, placeholder_text="What are you looking for?", width=200)
        self.search_entry.grid(row=0, column=1, sticky="w")

        self.search_entry.bind("<KeyRelease>", lambda e: sort_kanban(self, self.active_section))

        self.header_divider = CTkFrame(self.header, height=2, fg_color="#3E3D44", width=1200)
        self.header_divider.grid(row=2, column=0, sticky="ew", padx=(10,0), pady=(10,0))
        self.header_divider.grid_propagate(False)


    def create_sidebar(self):
        self.sidebar = CTkFrame(self, fg_color="#3E3D44", width=100)
        self.sidebar.grid(row=0, column=0, sticky="nsew", rowspan=2, padx=10, pady=20)
        self.sidebar.grid_rowconfigure(0, weight=1)
        self.sidebar.grid_columnconfigure(1, weight=1)
        self.sidebar.grid_propagate(False)

        self.kanban_logo = CTkImage(light_image=Image.open("assets/kanban_logo.png"), size=(24,24))
        self.pomodoro_logo = CTkImage(light_image=Image.open("assets/pomodoro_logo.png"), size=(20,20))
        self.left_sidebar = CTkFrame(self.sidebar, fg_color="#3E3D44", width=70)
        self.left_sidebar.grid(row=0, column=0, sticky="nsew", padx=0, pady=10)
        self.left_sidebar.grid_propagate(False)

        self.right_sidebar = CTkFrame(self.sidebar, fg_color="#1a191e")
        self.right_sidebar.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)
        self.right_sidebar.grid_remove()

    def create_views(self):
        self.home_view = CTkFrame(self, fg_color="transparent")
        self.home_view.grid(row=1, column=1, sticky="nsew", pady=20, padx=200)
        self.kanban_view = CTkFrame(self, fg_color="transparent")
        self.pomodoro_view = CTkFrame(self, fg_color="transparent")
        self.kanban_view.grid(row=1, column=1, sticky="nsew", pady=20, padx=(60, 0))
        self.pomodoro_view.grid(row=1, column=1, sticky="nsew", pady=20, padx=(20, 0))
        self.pomodoro_view.grid_remove()
        self.kanban_view.grid_remove()

    def initialize_manager(self):
        self.home_manager = HomeView(self)
        self.kanban_manager = KanbanView(self)
        self.pomodoro_manager = PomodoroView(self)

    def load_initial_view(self):
        self.left_side_widget()
        self.home_manager.load_home()

    def left_side_widget(self):
        # Store timer label properties before destroying widgets
        timer_text = None
        timer_font = None
        timer_color = None
        if hasattr(self, 'timer_label'):
            timer_text = self.timer_label.cget("text")
            timer_font = self.timer_label.cget("font")
            timer_color = self.timer_label.cget("text_color")
        
        timer_bg = None
        if hasattr(self, 'timer_frame'):
            timer_bg = self.timer_frame.cget("fg_color")
        
        for widget in self.left_sidebar.winfo_children():
            widget.destroy()


        if self.active_view == "home":
            home_color = "#1a191e"
            kanban_color = "transparent"
            pomodoro_color = "transparent"
        elif self.active_view == "kanban":
            kanban_color = "#1a191e"
            pomodoro_color = "transparent"
            home_color = "transparent"
        elif self.active_view == "pomodoro":
            pomodoro_color = "#1a191e"
            kanban_color = "transparent"
            home_color = "transparent"

        self.left_home_frame = CTkFrame(self.left_sidebar, fg_color=home_color, cursor="hand", corner_radius=16)
        self.left_home_frame.pack(fill="none", pady=12, padx=(10,0))
        home_icon = CTkLabel(self.left_home_frame, text="🏠", font=("Arial", 20))
        home_icon.grid(row=0, column=0, padx=10, pady=(5,0))
        home_label = CTkLabel(self.left_home_frame, text="Home", font=("Poppins", 12, "bold"))
        home_label.grid(row=1, column=0, padx=10, pady=(0,5))

        self.left_kanban_frame = CTkFrame(self.left_sidebar, fg_color=kanban_color, cursor="hand", corner_radius=16)
        self.left_kanban_frame.pack(fill="none", pady=12, padx=(15,5))
        image_kanban = CTkLabel(self.left_kanban_frame, image=self.kanban_logo, text="")
        image_kanban.grid(row=0, column=0, padx=10, pady=(5, 0))
        kanban_label = CTkLabel(self.left_kanban_frame, text="Kanban", font=("Poppins", 12, "bold"))
        kanban_label.grid(row=1, column=0, padx=10, pady=(0, 5))

        self.left_pomodoro_frame = CTkFrame(self.left_sidebar, fg_color=pomodoro_color, cursor="hand", corner_radius=16)
        self.left_pomodoro_frame.pack(fill="x", pady=12, padx=(10,0))
        image_pomodoro = CTkLabel(self.left_pomodoro_frame, image=self.pomodoro_logo, text="")
        image_pomodoro.grid(row=0, column=0, padx=7, pady=(5,0))
        pomodoro_label = CTkLabel(self.left_pomodoro_frame, text="Pomodoro", font=("Poppins", 12, "bold"))
        pomodoro_label.grid(row=1, column=0, padx=7, pady=(0,5))

        if timer_bg is not None:
            self.timer_frame = CTkFrame(self.left_sidebar, fg_color=timer_bg, corner_radius=16)
        else:
            self.timer_frame = CTkFrame(self.left_sidebar, fg_color="transparent", corner_radius=16)

        self.timer_frame.pack(fill="none", padx=(8,0), pady=12)

        if timer_text is not None:
            self.timer_label = CTkLabel(self.timer_frame, text=timer_text, font=timer_font, text_color=timer_color)
        else:
            self.timer_label = CTkLabel(self.timer_frame, text="", font=("Poppins", 12))
        self.timer_label.grid(row=0, column=0, padx=15, pady=5)


        self.info_frame = CTkFrame(self.left_sidebar, fg_color="transparent",cursor="hand", corner_radius=24)
        self.info_frame.pack(fill="none", padx=(10,0), side="bottom", pady=(0, 10))
        self.info_image = CTkLabel(self.info_frame, text="ℹ", font=("Arial", 24))
        self.info_image.grid(row=0, column=0, padx=15, pady=0)
        self.info_label = CTkLabel(self.info_frame, text="Info", font=("Poppins", 12, "bold"))
        self.info_label.grid(row=1, column=0, padx=15, pady=(5,0))

        self.left_home_frame.bind("<Button-1>", lambda e: show_home(self))
        home_icon.bind("<Button-1>", lambda e: show_home(self))
        home_label.bind("<Button-1>", lambda e: show_home(self))

        self.left_kanban_frame.bind("<Button-1>", lambda e: show_kanban(self))
        image_kanban.bind("<Button-1>", lambda e: show_kanban(self))
        kanban_label.bind("<Button-1>", lambda e: show_kanban(self))

        self.left_pomodoro_frame.bind("<Button-1>", lambda e: show_pomodoro(self))
        image_pomodoro.bind("<Button-1>", lambda e: show_pomodoro(self))
        pomodoro_label.bind("<Button-1>", lambda e: show_pomodoro(self))

        self.info_frame.bind("<Button-1>", lambda e: InfoModal(self))
        self.info_image.bind("<Button-1>", lambda e: InfoModal(self))
        self.info_label.bind("<Button-1>", lambda e: InfoModal(self))

    def update_header_buttons(self):
        self.kanban_data = load_data()
        if self.kanban_data:
            self.delete_image = CTkLabel(self.title_emoji_frame, image=self.delete_logo, text="", cursor="hand")
            self.delete_image.grid(row=0, column=3, padx=(10,0))
            self.delete_image.bind("<Button-1>", lambda e: delete_category_final(self, self.active_section))

            self.edit_image = CTkLabel(self.title_emoji_frame, image=self.edit_logo, text="", cursor="hand")
            self.edit_image.grid(row=0, column=2, padx=(10,0))
            self.edit_image.bind("<Button-1>", lambda e: open_edit_category(self, self.active_section, self.kanban_data[self.active_section].get("emoji", ""), self.kanban_data[self.active_section].get("title", "")))

if __name__ == "__main__":
    app = Todo()
    app.mainloop()
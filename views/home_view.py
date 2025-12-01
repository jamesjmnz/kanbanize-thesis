from datetime import datetime, timedelta
from customtkinter import *
from services.base_service import load_data
from controllers.view_controller import show_kanban, set_active

class HomeTaskCard(CTkFrame):
    def __init__(self, master, title, note, due_date, priority, id, genre_id, genre_title, genre_emoji, category, app):
        super().__init__(master, fg_color="#2a2a2a", corner_radius=12, border_width=1, border_color="#3a3a3a", cursor="hand")
        self.grid_propagate(False)
        self.genre_id = genre_id
        self.category = category
     

        self.app = app


         # Priority color
        if priority == "low":
            color = "#4a90e2"
        elif priority == "medium":
            color = "#f5a623"
        else:
            color = "#d0021b"

        self.grid_columnconfigure(0, weight=1)
        priority_frame = CTkFrame(self, fg_color=color, width=55, height=5, corner_radius=2)
        priority_frame.grid(row=0, column=0, sticky="w", padx=15, pady=(20,8))

        content_frame = CTkFrame(self, fg_color="transparent")
        content_frame.grid(row=1, column=0, sticky="nsew", padx=12, pady=(0,7))
        content_frame.grid_columnconfigure(0, weight=1)

        header_frame = CTkFrame(content_frame, fg_color="transparent")
        header_frame.grid(row=0, column=0, sticky="ew", pady=(0,5))
        header_frame.grid_columnconfigure(0, weight=1)

        if genre_emoji:
            genre_emoji_label = CTkLabel(header_frame, text=f'{genre_emoji}   {genre_title}', font=("Poppins", 15, "bold"), text_color="#b0b0b0")
        else:
            genre_emoji_label = CTkLabel(header_frame, text=genre_title, font=("Poppins", 15, "bold"), text_color="#b0b0b0")
        genre_emoji_label.grid(row=0, column=0, sticky="w")

        category_badge = CTkFrame(header_frame, fg_color="#3a3a3a", corner_radius=8)
        category_badge.grid(row=0, column=1, sticky="e")
        category_label = CTkLabel(category_badge, text=category, font=("Poppins", 12), text_color="#888888")
        category_label.grid(row=0, column=0, padx=8, pady=2)

        title_label = CTkLabel(content_frame, text=title, font=("Poppins", 20, "bold"))
        title_label.grid(row=1, column=0, sticky="w", pady=(0,2))

        if note:
            note_label = CTkLabel(content_frame, text=note, font=("Poppins", 12), text_color="#888888")
            note_label.grid(row=2, column=0, sticky="w", pady=(0, 8))
        
        date_label = CTkLabel(content_frame, text=f"📅 {due_date}", font=("Poppins", 12), text_color="#888888")
        date_label.grid(row=3, column=0, sticky="w", pady=(0,8))

        self.bind("<Button-1>", self.on_click)
        self.bind("<Enter>", self.on_hover)
        self.bind("<Leave>", self.on_leave)

        for child in self.winfo_children():
            child.bind("<Button-1>", self.on_click)
            child.bind("<Enter>", self.on_hover)
            child.bind("<Leave>", self.on_leave)

            for grandchild in child.winfo_children():
                grandchild.bind("<Button-1>", self.on_click)
                grandchild.bind("<Enter>", self.on_hover)
                grandchild.bind("<Leave>", self.on_leave)
        

    def on_hover(self, event):
            self.configure(fg_color="#333333")
    def on_leave(self, event):
            self.configure(fg_color="#2a2a2a")
    def on_click(self, event):
            show_kanban(self.app)
            set_active(self.app, self.genre_id)
            
            



        

class HomeView:
    def __init__(self, app):
        self.app = app
        self.current_filter = "Today"
        self.current_page = 1
        self.tasks_per_page = 10
      

    def load_home(self):
        kanban_data = load_data()
        
        if not kanban_data:
            self.show_empty_state()
            return
        
        # Clear all_tasks to prevent duplicates when switching tabs
        self.all_tasks = []
       
        for genre_id, genre_data in kanban_data.items():
            genre_title = genre_data.get("title", "")
            genre_emoji = genre_data.get("emoji", "")

            for category, tasks in genre_data.items():
                if category in ["title", "emoji", "Done"]:
                    continue

                for task in tasks:
                    task_info = {
                        "task": task,
                        "genre_id": genre_id,
                        "genre_title": genre_title,
                        "genre_emoji": genre_emoji,
                        "category": category
                    }
                    self.all_tasks.append(task_info)

        if not self.all_tasks:
            self.show_empty_state()
            return

        for widget in self.app.home_view.winfo_children():
            widget.destroy()

        
        self.all_tasks.sort(key=lambda task_info: self.get_task_overdue(task_info["task"]))

        

       


        # Configure main grid - consistent with empty state
        self.app.home_view.grid_columnconfigure(0, weight=1)
        self.app.home_view.grid_rowconfigure(0, weight=0)  # Header row
        self.app.home_view.grid_rowconfigure(1, weight=1)  # Content row
        self.app.home_view.grid_rowconfigure(2, weight=0)  # Pagination row
        
        self.create_header() # FUNC


        self.scrollable_frame = CTkScrollableFrame(self.app.home_view, fg_color="transparent") #PARENT IN FUNC
        self.scrollable_frame.grid(row=1, column=0, sticky="nsew")
        self.scrollable_frame.grid_columnconfigure(0, weight=1)
        self.scrollable_frame.grid_rowconfigure(0, weight=1)

       

        self.apply_filter()





    def show_empty_state(self):
        for widget in self.app.home_view.winfo_children():
            widget.destroy()

       

        # Use the same grid configuration as when there are tasks
        self.app.home_view.grid_columnconfigure(0, weight=1)
        self.app.home_view.grid_rowconfigure(0, weight=1)  # Header row
        self.app.home_view.grid_rowconfigure(1, weight=1)  # Content row
        self.app.home_view.grid_rowconfigure(2, weight=1)  # Pagination row (empty but consistent)
        
        # Create header even when empty to maintain layout consistency
        
        
        # Create empty state in scrollable frame to match structure
        self.scrollable_frame = CTkFrame(self.app.home_view, fg_color="transparent")
        self.scrollable_frame.grid(row=1, column=0, sticky="nsew")
        self.scrollable_frame.grid_columnconfigure(0, weight=1)
        self.scrollable_frame.grid_rowconfigure(0, weight=1)
        
        self.empty_frame = CTkFrame(self.scrollable_frame, fg_color="transparent")
        self.empty_frame.grid(row=0, column=0, sticky="nsew", pady=50)
        self.empty_frame.grid_columnconfigure(0, weight=1)
        self.empty_frame.grid_rowconfigure(0, weight=1)
        self.empty_frame.grid_rowconfigure(4, weight=1)

        empty_icon = CTkLabel(self.empty_frame, text="📝", font=("Arial", 48))
        empty_icon.grid(row=1, column=0, sticky="ew")

        empty_title = CTkLabel(self.empty_frame, text="No Tasks Available", font=("Poppins", 32, "bold"))
        empty_title.grid(row=2, column=0, sticky="ew")
   
        empty_subtitle = CTkLabel(self.empty_frame, text="Create some tasks in your Kanban boards to see them here.", font=("Poppins", 14))
        empty_subtitle.grid(row=3, column=0, sticky="ew")
    

    def create_header(self):
        header_frame = CTkFrame(self.app.home_view, fg_color="transparent", height=130)
        header_frame.grid(row=0, column=0, sticky="ew", padx=(20, 20), pady=(20,10))
        header_frame.grid_propagate(False)
        header_frame.grid_columnconfigure(0, weight=1)
        header_frame.grid_columnconfigure(1, weight=0)


        title_frame = CTkFrame(header_frame, fg_color="transparent")
        title_frame.grid(row=0, column=0, sticky="w")
        self.title_label = CTkLabel(title_frame, text="Upcoming Tasks", font=("Poppins", 24, "bold"))
        self.title_label.grid(row=0, column=0, sticky="w")
        self.stats_label = CTkLabel(title_frame, text=f"0 tasks for today", font=("Poppins", 12), text_color="#888888")
        self.stats_label.grid(row=1, column=0, sticky="w")
        
        filter_frame = CTkFrame(header_frame, fg_color="#2a2a2a", corner_radius=12)
        filter_frame.grid(row=0, column=1, sticky="e", pady=15, padx=25)

        filter_label = CTkLabel(filter_frame, text="Filters:", font=("Poppins", 12, "bold"))
        filter_label.grid(row=0, column=0, padx=20, pady=15)


        self.filter_today = CTkButton(filter_frame, text=f"Today", font=("Poppins", 12, "bold"), command=lambda: self.set_filter("Today"), width=50)
        self.filter_today.grid(row=0, column=1,padx=10, pady=15)

        self.filter_week = CTkButton(filter_frame, text="This Week", font=("Poppins", 12, "bold"), command=lambda: self.set_filter("This Week"), width=50)
        self.filter_week.grid(row=0, column=2, padx=10, pady=15)

        self.filter_all_tasks = CTkButton(filter_frame, text="All Tasks", font=("Poppins", 12, "bold"), command=lambda: self.set_filter("All Tasks"), width=50)
        self.filter_all_tasks.grid(row=0, column=3,padx=10, pady=15)

        self.filter_overdue = CTkButton(filter_frame, text="Overdue", font=("Poppins", 12, "bold"), command=lambda: self.set_filter("Overdue"), width=50)
        self.filter_overdue.grid(row=0, column=4,padx=10, pady=15)

        self.sub_header_frame = CTkFrame(header_frame, fg_color="transparent")
        self.sub_header_frame.grid(row=1, column=0, sticky="ew", pady=(10, 0))

    

        

        
        # Set initial filter state
        self.set_filter(self.current_filter)

    def set_filter(self, filter_name):
        self.current_filter = filter_name
        self.current_page = 1
        # Only delete if there's actual text (not placeholder)
      

        filters = {
            "Today": self.filter_today,
            "This Week": self.filter_week,
            "Overdue": self.filter_overdue,
            "All Tasks": self.filter_all_tasks
        }

        for name, button in filters.items():
            if name == filter_name:
                button.configure(fg_color="#4a90e2", text_color="#ffffff")
            else:
                button.configure(fg_color="transparent", text_color="#888888")

        self.update_header_stats()
        self.apply_filter()

        

    def update_header_stats(self):
        filtered_tasks = sorted(self.filter_tasks(self.all_tasks, self.current_filter), key=lambda task_info: self.get_task_overdue(task_info["task"]))
        self.stats_label.configure(text=f"{len(filtered_tasks)} tasks for {self.current_filter}")



    def apply_filter(self, query_task=None):
        if not hasattr(self, 'scrollable_frame') or not self.scrollable_frame.winfo_exists():
            return
        try:
            for widget in self.scrollable_frame.winfo_children():
                widget.destroy()
        except:
            return

        if hasattr(self, "pagination_frame") and self.pagination_frame.winfo_exists():
            self.pagination_frame.destroy()

        if query_task:
            filtered_tasks = self.filter_tasks(query_task, self.current_filter)
        else:
             filtered_tasks = self.filter_tasks(self.all_tasks, self.current_filter)


        if not filtered_tasks:
            self.show_no_tasks_message()
            self.sub_header_frame.grid_remove()
            return

        total_tasks = len(filtered_tasks)
        total_pages = (total_tasks + self.tasks_per_page -1) // self.tasks_per_page if total_tasks > 1 else 1

        start_idx = (self.current_page - 1) * self.tasks_per_page
        end_idx = self.current_page * self.tasks_per_page


        
        tasks_by_date = self.group_tasks_by_date(filtered_tasks[start_idx:end_idx])

        for date_str, tasks in tasks_by_date.items():
            self.create_date_section(date_str, tasks)

        if total_pages > 1:
            self.show_pagination(total_pages, total_tasks)
        
        if total_tasks >= 2:
            self.sub_header_frame.grid()
        else:
            self.sub_header_frame.grid_remove()


    
    def filter_tasks(self, tasks, filter_type):
        overdue_today = datetime.now()
        today = datetime.now().date()

       

        if filter_type == "Overdue":
            self.title_label.configure(text="Overdue Tasks")
        else:
            self.title_label.configure(text="Upcoming Tasks")

        if filter_type == "Today":
            return [task for task in tasks if self.get_task_date(task["task"]) == today and self.get_task_overdue(task["task"]) > overdue_today ]
    
        elif filter_type == "Overdue":
            return [task for task in tasks if self.get_task_overdue(task["task"]) < overdue_today]

        elif filter_type == "All Tasks":
            return [task for task in tasks if self.get_task_overdue(task["task"]) > overdue_today]

        elif filter_type == "This Week":
            week_start = today - timedelta(days=today.weekday())
            week_end = week_start + timedelta(days=6)
            return [task for task in tasks if self.get_task_date(task["task"]) and week_start <= self.get_task_date(task["task"]) <= week_end and self.get_task_overdue(task["task"]) > overdue_today]

        else:
            return [task for task in tasks if self.get_task_date(task["task"]) == today]


    def get_task_date(self, task):
        try:
            due_date_str = task["due_date"]
            date_obj = datetime.strptime(due_date_str, "%b %d, %Y - %I:%M %p")
            return date_obj.date()  # Return date object instead of datetime
        except:
            return None

    def get_task_overdue(self, task):
        try:
            due_date_str = task["due_date"]
            obj_date = datetime.strptime(due_date_str, "%b %d, %Y - %I:%M %p")
            return obj_date
        except:
            return None

    def show_no_tasks_message(self):
        no_tasks_frame = CTkFrame(self.scrollable_frame, fg_color="transparent")
        no_tasks_frame.grid(row=0, column=0, sticky="nsew", pady=50)
        no_tasks_frame.grid_columnconfigure(0, weight=1)
        no_tasks_frame.grid_rowconfigure(0, weight=1)
        no_tasks_frame.grid_rowconfigure(3, weight=1)
        
        no_tasks_icon = CTkLabel(no_tasks_frame, text="🔍", font=("Arial", 36))
        no_tasks_icon.grid(row=1, column=0, sticky="", pady=(0,15))

        no_tasks_title = CTkLabel(no_tasks_frame, text=f"No tasks for {self.current_filter.lower()}", font=("Poppins", 16, "bold"))
        no_tasks_title.grid(row=2, column=0, sticky="", pady=(0,8))

        no_tasks_subtitle = CTkLabel(no_tasks_frame, text="Try selecting a different filter.", font=("Poppins", 12))
        no_tasks_subtitle.grid(row=3, column=0, sticky="")


    
    def group_tasks_by_date(self, all_tasks):
        tasks_by_date = {}

        for task_info in all_tasks:
            task = task_info["task"]
            due_date_str = task["due_date"]

            date_obj = datetime.strptime(due_date_str, "%b %d, %Y - %I:%M %p")
            date_key = date_obj.strftime("%b %d, %Y")

            if date_key not in tasks_by_date:
                tasks_by_date[date_key] = []
            
            tasks_by_date[date_key].append(task_info)

        sorted_dates = sorted(tasks_by_date.keys(), key=lambda x: self.parse_data_for_sorting(x))

        return {date:tasks_by_date[date] for date in sorted_dates}


    def parse_data_for_sorting(self, str_date):

        date_obj = datetime.strptime(str_date, "%b %d, %Y")
        return date_obj


    def create_date_section(self, date_str, tasks):
        data_frame = CTkFrame(self.scrollable_frame, fg_color="#2a2a2a", corner_radius=12, border_width=1, border_color="#3a3a3a")
        data_frame.grid(row=self.scrollable_frame.grid_size()[1], column=0, sticky="ew", pady=(0,15))
        data_frame.grid_columnconfigure(0, weight=1)


        header_frame = CTkFrame(data_frame, fg_color="transparent")
        header_frame.grid(row=0, column=0, sticky="ew", padx=20, pady=15)
        header_frame.grid_columnconfigure(0, weight=1)

        date_info_frame = CTkFrame(header_frame, fg_color="transparent")
        date_info_frame.grid(row=0, column=0, sticky="w")

        display_date = self.get_display_date(date_str)
        date_label = CTkLabel(date_info_frame, text=display_date, font=("Poppins", 18, "bold"))
        date_label.grid(row=0, column=0, sticky="w")

        if display_date != date_str:
            original_date_label = CTkLabel(date_info_frame, text=date_str, font=("Poppins", 12), text_color="#888888")
            original_date_label.grid(row=1, column=0, sticky="w", pady=(2,0))


        count_frame = CTkFrame(header_frame, fg_color="transparent")
        count_frame.grid(row=0, column=1, sticky="e")

        count_icon = CTkLabel(count_frame, text="🗒️", font=("Arial", 14))
        count_icon.grid(row=0, column=0, padx=(0,6))

        count_label = CTkLabel(count_frame, text=f"{len(tasks)} tasks", font=("Poppins", 14, "bold"), text_color="#4a90e2")
        count_label.grid(row=0, column=1)

        tasks_frame = CTkFrame(data_frame, fg_color="transparent")
        tasks_frame.grid(row=1, column=0, sticky="ew", padx=20, pady=(0,20))
        tasks_frame.grid_columnconfigure(0, weight=1)

        for i, task_info in enumerate(tasks):
            task = task_info["task"]
            HomeTaskCard(
                tasks_frame,
                task["title"],
                task["note"],
                task["due_date"],
                task["priority"],
                task["id"],
                task_info["genre_id"],
                task_info["genre_title"],
                task_info["genre_emoji"],
                task_info["category"],
                self.app
            ).grid(row=i, column=0, sticky="ew", pady=(0,10))
        

    def get_display_date(self, date_str):
        date_obj = datetime.strptime(date_str, "%b %d, %Y")
        today_time = datetime.now()
        today = datetime.now().date()
        tomorrow = today + timedelta(days=1)

        if date_obj.date() == today and date_obj.now() >= today_time:
            return "Today"
        elif date_obj.date() == tomorrow:
            return "Tomorrow"
        else:
            return date_str
        

    def show_pagination(self, max_page, length_tasks):
        
        if self.current_page < max_page:
            tasks_count = self.current_page * 10
        else:
            tasks_count = length_tasks



        self.pagination_frame = CTkFrame(self.app.home_view, fg_color="transparent", height=60)
        self.pagination_frame.grid(row=2, column=0, sticky="ew")
        self.pagination_frame.grid_columnconfigure(0, weight=1)

        self.info_frame = CTkFrame(self.pagination_frame, fg_color="transparent")
        self.info_frame.grid(row=0, column=0, sticky="w", pady=10)
        self.info_tasks_label = CTkLabel(self.info_frame, text=f"Showing {tasks_count} out of {length_tasks} tasks", font=("Poppins", 12))
        self.info_tasks_label.grid(row=0, column=0, sticky="w", padx=10)
        self.info_pages_label = CTkLabel(self.info_frame, text=f"Page {self.current_page} out of {max_page}", font=("Poppins", 12))
        self.info_pages_label.grid(row=0, column=1, sticky="w", padx=25)

        

        self.buttons_frame = CTkFrame(self.pagination_frame, fg_color="transparent")
        self.buttons_frame.grid(row=0, column=1, sticky="e", pady=10)

        self.first_btn = CTkButton(self.buttons_frame, text="<<", command=self.go_to_first, state="disabled" if self.current_page == 1 else "normal", font=("Poppins", 14), width=5)
        self.first_btn.grid(row=0, column=0, sticky="w", padx=10,)


        self.prev_btn = CTkButton(self.buttons_frame, text="<", command=self.go_to_prev, state="disabled" if self.current_page == 1 else "normal", font=("Poppins", 14), width=5)
        self.prev_btn.grid(row=0, column=1, sticky="w", padx=10,)

        page_numbers = self.get_page_num(max_page)

        for i, page in enumerate(page_numbers, 2):
            page_btn = CTkButton(self.buttons_frame, text=str(page), width=30, fg_color="#4a90e2" if page == self.current_page else "#2a2a2a", command=lambda p=page: self.go_to_page(p))
            page_btn.grid(row=0, column=i, padx=5, pady=3)

        self.next_btn = CTkButton(self.buttons_frame, text=">", command=self.go_to_next, state="disabled" if self.current_page == max_page else "normal", font=("Poppins", 14), width=5)
        self.next_btn.grid(row=0, column=7, sticky="w", padx=10)

        self.last_btn = CTkButton(self.buttons_frame, text=">>", command= lambda: self.go_to_last(max_page), state="disabled" if self.current_page == max_page else "normal", font=("Poppins", 14), width=5)
        self.last_btn.grid(row=0, column=8, sticky="w", padx=10,)

    
    def go_to_next(self):
        self.current_page += 1
        self.apply_filter()

    def go_to_prev(self):
        self.current_page -= 1
        self.apply_filter()


    def go_to_page(self, page_num):
        self.current_page = page_num
        self.apply_filter()

    def go_to_first(self):
        self.current_page = 1
        self.apply_filter()

    def go_to_last(self, max_page):
        self.current_page = max_page
        self.apply_filter()

    
    def get_page_num(self, max_pages, max_visible=5):
        start_page = max(1, self.current_page - max_visible // 2)
        end_page = min(max_pages, start_page  + max_visible - 1)

        if end_page - start_page + 1  < max_visible:
            start_page = max(1, end_page - max_visible + 1)

        return list(range(start_page, end_page + 1))


  
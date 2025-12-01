from customtkinter import *
from services.base_service import load_data
import tkinter as tk
from datetime import datetime
from controllers.category_controller import open_add_category
from controllers.task_controller import open_add_modal, open_edit_modal, delete_task_final, move_task_final, delete_all_task
from controllers.view_controller import set_active

class TaskCard(CTkFrame):
    def __init__(self, master, title, note, due_date, priority, task_id, delete_callback, edit_callback, status, category_id, app):
        super().__init__(master, fg_color="#1a191e")
        

        self.pack_propagate(True)
        self.app = app
       
       

        if priority == "low":
            color = "#6a94ce"
        elif priority == "medium":
            color = "#f0b771"
        else:
            color = "#e46c6d"

        overdue = self.overdue_checker(due_date)

        if overdue:
            date_color = "red"

            
            
        else:
            date_color = "#727272"


        header_card = CTkFrame(self, fg_color="transparent")
        header_card.pack(anchor="w", fill="x", pady=0)
        header_card.grid_columnconfigure(0, weight=1)
      

        CTkFrame(header_card, fg_color=color, width=80, height=5).grid(row=0, column=0, sticky="w", padx=5, pady=(0,0))
        three_dots = CTkButton(header_card, text="⋮", width=25, height=0, fg_color="transparent", hover_color="#3E3D44", corner_radius=8, cursor="hand")
        three_dots.grid(row=0, column=1, pady=(5,0), padx=2)
        three_dots.bind("<Button-1>", self.show_menu)

        is_done = status == "Done"
        title_font = ("Poppins", 14, "overstrike") if is_done else ("Poppins", 14)
        title_color = "#727272" if is_done else None
        note_font = ("Poppins", 11, "overstrike") if is_done else ("Poppins", 11, "normal")

        title_card=CTkLabel(self, wraplength=250, text=title, text_color=title_color, font=title_font)
        title_card.pack(anchor="w", padx=5, pady=0)
       


        if len(note.strip()) >= 1:
            note_card = CTkLabel(self, text_color="#727272", wraplength=220, text=note, justify="left", font=note_font)
            note_card.pack(anchor="w", padx=5, pady=0)
            
        color_prio = CTkLabel(self, text_color=date_color, text=due_date, justify="left", font=("Poppins", 10))
        color_prio.pack(anchor="w", padx=5, pady=(0,10))
       


        self.menu = tk.Menu(self, tearoff=0, bg="#2b2b2b", fg="white", activebackground="#565b5e", font=("Poppins", 10))
        statuses = ["Backlog", "To Do", "In Progress", "Waiting", "Done"]
        for destination_status in statuses:
            if destination_status == status:
                continue
            self.menu.add_command(
                label=f"Move to {destination_status}",
                command=lambda s=destination_status: move_task_final(self.app, category_id, status, s, task_id),
            )
        
        self.menu.add_separator()
        self.menu.add_command(
            label="Edit Task",
            command=lambda: edit_callback(self.app, task_id, title, note, priority, due_date, category_id, status),
        )
        self.menu.add_command(
            label="Delete Task",
            command=lambda: delete_callback(self.app, category_id, status, task_id),
        )
      

    def show_menu(self, event):
        self.menu.tk_popup(event.x_root, event.y_root)
    
    def overdue_checker(self, due_date):
        today = datetime.today()
        obj_date = datetime.strptime(due_date, "%b %d, %Y - %I:%M %p")

        if today > obj_date:
            return True
        else:
            return False


  


    

    



class KanbanView:
    def __init__(self, app):
        self.app = app

    def build_sidebar(self):
        self.app.kanban_data = load_data()
        
        if len(self.app.kanban_data) > 17 and not isinstance(self.app.right_sidebar, CTkScrollableFrame):
            self.app.right_sidebar.destroy()
            self.app.right_sidebar = CTkScrollableFrame(self.app.sidebar, fg_color="#1a191e")
            self.app.right_sidebar.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)        
       
        elif len(self.app.kanban_data) <= 17 and isinstance(self.app.right_sidebar, CTkScrollableFrame):
            self.app.right_sidebar.destroy()
            self.app.right_sidebar = CTkFrame(self.app.sidebar, fg_color="#1a191e")
            self.app.right_sidebar.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)   

        for widget in self.app.right_sidebar.winfo_children():
            widget.destroy()
        
        self.add_category_frame = CTkFrame(self.app.right_sidebar, fg_color="transparent")
        self.add_category_frame.pack(fill="x", pady=10, padx=5)
        CTkButton(
            self.add_category_frame,
            text="+  Add Category",
            fg_color="transparent",
            command=lambda: open_add_category(self.app),
            font=("Arial", 14, "bold"),
        ).pack(fill="x")
        
        if not self.app.kanban_data:
            CTkLabel(
                self.app.right_sidebar,
                text_color="#727272",
                text="No categories yet",
                font=("Poppins", 14),
            ).pack(fill="x", pady=10)
            return
        else:
    
            for category_id, category_data in self.app.kanban_data.items():

                color = "#3E3D44" if category_id == self.app.active_section else "transparent"


                total_tasks = sum(len(tasks) for key, tasks in category_data.items() if isinstance(tasks, list))
                btn_frame = CTkFrame(self.app.right_sidebar, fg_color=color, corner_radius=10, cursor="hand")
                btn_frame.pack(fill="x", padx=5, pady=5)
                btn_frame.grid_columnconfigure(0, weight=1)
                btn_frame.grid_columnconfigure(1, weight=0)

                emoji_text_label = CTkFrame(btn_frame, fg_color="transparent")
                emoji_text_label.grid(row=0, column=0, sticky="w", pady=5, padx=5)
                emoji = category_data.get("emoji", "")
                title_label = CTkLabel(emoji_text_label, text=category_data.get("title", ""), font=("Arial", 14, "bold"))
                if emoji:
                    emoji_label = CTkLabel(emoji_text_label, text=emoji)
                    emoji_label.grid(row=0, column=0, pady=1, padx=(0,5))
                    title_label.grid(row=0, column=1, pady=1, padx=(5,0))
                    emoji_label.bind("<Button-1>", lambda e, c=category_id: set_active(self.app, c))
                else:
                    title_label.grid(row=0, column=0, pady=1, padx=0)
                total_label = CTkLabel(btn_frame, text=total_tasks)
                total_label.grid(row=0, column=1, pady=1, padx=5)
                
                
                btn_frame.bind("<Button-1>", lambda e, c=category_id: set_active(self.app, c))
                title_label.bind("<Button-1>", lambda e, c=category_id: set_active(self.app, c))
                total_label.bind("<Button-1>", lambda e, c=category_id: set_active(self.app, c))


    def load_kanban(self, category_id, sort=None, sort_prio="Default", search_query=None):
        for widget in self.app.kanban_view.winfo_children():
            widget.destroy()

        self.kanban_data = load_data()

        if not self.kanban_data:
            CTkLabel(self.app.kanban_view, text="No data available.", font=("Poppins", 14)).pack(expand=True)
            return
       
        else:
            if category_id is None or category_id not in self.kanban_data:
                category_id = next(iter(self.kanban_data))
                self.app.active_section = category_id

            category_data = self.kanban_data[category_id]
      
            for index, (status, tasks) in enumerate(category_data.items()):

                if status in ["emoji", "title"]:
                    continue

                if sort_prio != "Default":
                    tasks = [task for task in tasks if task["priority"] == sort_prio]
                
                if search_query and len(search_query.strip()) > 1:
                    tasks = [task for task in tasks if search_query.lower() in task["title"].lower()]
                
                    


                if sort and sort != "Default":
                    if sort == "Priority ↓":
                        tasks = self.sort_by_priority(tasks, reverse=True)
                    elif sort == "Priority ↑":
                        tasks = self.sort_by_priority(tasks, reverse=False)
                    elif sort == "Date ↑":
                        tasks = self.sort_by_date(tasks, reverse=False)
                    elif sort == "Date ↓":
                        tasks = self.sort_by_date(tasks, reverse=True)

                kanban_frame = CTkFrame(self.app.kanban_view, fg_color="#3e3d44", width=275, corner_radius=20)
                kanban_frame.grid(row=0, column=index, sticky="ne", padx=5, pady=10)
                kanban_frame.grid_propagate(True)
                kanban_frame.grid_columnconfigure(0, weight=1)
                kanban_frame.grid_rowconfigure(1, weight=0)

                header_kanban = CTkFrame(kanban_frame, fg_color="transparent", height=500)
                header_kanban.grid(row=0, column=0, sticky="ew", padx=5, pady=(10,5))
                header_kanban.grid_columnconfigure(0, weight=1)
                CTkLabel(header_kanban, text=status, font=("Poppins", 14, "normal")).grid(row=0, sticky="w", column=0, padx=10, pady=5)
                CTkLabel(header_kanban, text=len(tasks)).grid(row=0, sticky="e", column=1,padx=10,pady=5)

                if len(tasks) >= 5:
                    card_content = CTkScrollableFrame(kanban_frame, fg_color="transparent", height=610, width=225, scrollbar_button_color="#5b5b5b")
                    card_content.grid(row=1, column=0, sticky="nsew", pady=0, padx=2.5)
                else:
                    card_content = CTkFrame(kanban_frame, fg_color="transparent")
                    card_content.grid(row=1, column=0, sticky="nsew", pady=0, padx=5)

                if len(tasks) >= 1:
                    for t in tasks:
                        TaskCard(
                            card_content,
                            t["title"],
                            t["note"],
                            t["due_date"],
                            t["priority"],
                            t["id"],
                            status=status,
                            category_id=category_id,
                            delete_callback=delete_task_final,
                            edit_callback=open_edit_modal,
                            app=self.app,
                        ).pack(fill="x", pady=5)
                else:
                    CTkLabel(card_content, text="No tasks found.", font=("Poppins", 15, "bold")).pack(padx=40, pady=20, fill="x")

                footer_kanban = CTkFrame(kanban_frame, fg_color="transparent", corner_radius=20)
                footer_kanban.grid(row=2, column=0, sticky="ew", padx=5, pady=10)
                footer_kanban.grid_columnconfigure(0, weight=1)
                if status != "Done":
                    btn1 = CTkButton(
                        footer_kanban,
                        text="+  Add Task",
                        fg_color="transparent",
                        command=lambda col=status, cat=category_id: open_add_modal(self.app, cat, col),
                    )
                    btn1.grid(row=0, column=0, sticky="ew", pady=5)
                else:
                    is_disable = "disabled" if len(tasks) <= 0 else "normal"
                  
                    btn1 = CTkButton(
                        footer_kanban,
                        state=is_disable,
                        text="x  Erase All",
                        fg_color="#2a2a2a",
                        command=lambda cat=category_id, col=status: delete_all_task(self.app, cat, col),
                    )
                     
               
                    btn1.grid(row=0, column=0, sticky="ew", pady=5)


    def sort_by_priority(self, tasks, reverse=True):
        priority_order = {"high": 1, "medium": 2, "low": 3}
        return sorted(tasks, key=lambda t: priority_order[t["priority"]], reverse=reverse)


    def sort_by_date(self, tasks, reverse=True):
        return sorted(tasks, key=lambda t: datetime.strptime(t["due_date"], "%b %d, %Y - %I:%M %p"), reverse=reverse)


    
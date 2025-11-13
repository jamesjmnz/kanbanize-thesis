from customtkinter import *
from services.task_service import create_task
from CTkMessagebox import CTkMessagebox
from modals.calendar_modal import DateTimePickerModal
from utils.center_modal import center_modal
from controllers.view_controller import refresh_header

class AddTaskModal(CTkToplevel):
    def __init__(self, master, category_id: str, status: str, on_add, render_count):
        super().__init__(master)
        self.transient(master)
        self.app = master
        self.grab_set()
        self.title(f"Add task in {status}")
        center_modal(self, 480, 520)
        self.resizable(False, False)
        self.category_id = category_id
        self.status = status
        self.on_add = on_add
        self.render_count = render_count
        self.grid_columnconfigure(0, weight=2)
        self.font = ("Poppins", 13)
        self.max_title = 50
        self.max_note = 250
    
        add_task_label = CTkLabel(self, text="Add New Task", font=("Arial", 18, "bold"))
        add_task_label.grid(row=0, column=0, sticky="ew", pady=(10, 0))

        self.title_frame = CTkFrame(self, fg_color="transparent")
        self.title_frame.grid(row=1, column=0, padx=20, pady=10, sticky="ew")
        self.title_frame.columnconfigure(0, weight=1)
        self.title_label = CTkLabel(self.title_frame, text="Enter title:", font=self.font)
        self.title_label.grid(row=0, column=0, columnspan=2, pady=(0, 2), sticky="w")
        self.title_entry = CTkEntry(self.title_frame, placeholder_text="What do you need to do?")
        self.title_entry.grid(row=1, column=0, sticky="ew")
        self.title_entry.bind("<KeyRelease>", self.update_title_counter)
        self.title_counter = CTkLabel(self.title_frame, text=f"0/{self.max_title}")
        self.title_counter.grid(row=2, column=0, sticky="w")
        
        self.note_frame = CTkFrame(self, fg_color="transparent")
        self.note_frame.grid(row=2, column=0, sticky="ew", padx=20, pady=10)
        self.note_frame.grid_columnconfigure(0, weight=1)
        self.note_label = CTkLabel(self.note_frame, text="Enter note: ", font=self.font)
        self.note_label.grid(row=0, column=0, sticky="w")
        self.note_entry = CTkTextbox(self.note_frame, height=120, font=self.font)
        self.note_entry.bind("<KeyRelease>", self.update_note_counter)
        self.note_entry.grid(row=1, column=0, sticky="ew")
        self.note_counter = CTkLabel(self.note_frame, text=f"0/{self.max_note}")
        self.note_counter.grid(row=2, column=0, sticky="w")

        self.bottom_frame = CTkFrame(self, fg_color="transparent")
        self.bottom_frame.grid(row=3, column=0, sticky="ew", padx=20, pady=10)
        self.bottom_frame.grid_columnconfigure(0, weight=1)
        self.bottom_frame.grid_columnconfigure(1, weight=1)

        self.priority_frame = CTkFrame(self.bottom_frame, fg_color="transparent")
        self.priority_frame.grid(row=0, column=0, sticky="ew", padx=(0, 5))
        self.priority_label = CTkLabel(self.priority_frame, text="Enter priority:", font=self.font)
        self.priority_label.grid(row=0, column=0, sticky="w")
        self.priority_entry = CTkOptionMenu(self.priority_frame, values=["low", "medium", "high"], width=182)
        self.priority_entry.grid(row=1, column=0, sticky="ew")

        self.date_frame = CTkFrame(self.bottom_frame, fg_color="transparent")
        self.date_frame.grid(row=0, column=1, sticky="ew", padx=(5,0 ))
        self.date_label = CTkLabel(self.date_frame, text="Due date:", font=self.font)
        self.date_label.grid(row=0, column=0, sticky="w")
        self.date_entry = CTkEntry(self.date_frame, placeholder_text="Click to select date", width=182)
        self.date_entry.grid(row=1, column=0, sticky="ew")
        self.date_entry.bind("<Key>", lambda e: "break")
        self.date_entry.bind("<Button-1>", self.open_modal)

        CTkButton(self, text="Add Task", command=self.save_task).grid(row=5, column=0, padx=20, pady=(20, 10))


    def update_title_counter(self, event=None):
        text = self.title_entry.get().strip()

        if len(text) > self.max_title:
            self.title_entry.delete(self.max_title, "end")

        self.title_counter.configure(text=f"{len(self.title_entry.get())}/{self.max_title}")

    def update_note_counter(self, event=None):
        text = self.note_entry.get("1.0", "end-1c")

        if len(text) > self.max_note:
            self.note_entry.delete("1.0", "end")
            self.note_entry.insert("1.0", text[:self.max_note])

        self.note_counter.configure(text=f"{len(self.note_entry.get("1.0", "end-1c"))} / {self.max_note}")

    def open_modal(self, event):
        current_value = self.date_entry.get() or None
        DateTimePickerModal(self, self.set_date, current_value)
    
    def set_date(self, date_str):
        self.date_entry.delete(0, "end")
        self.date_entry.insert(0, date_str)

    
    def save_task(self):
        title = self.title_entry.get().strip()
        note = self.note_entry.get("1.0", "end").strip()
        priority = self.priority_entry.get()
        date = self.date_entry.get()

        missing = []

        if not title:
            missing.append("Title")
        if not date:
            missing.append("Date")

        

        if missing:
            msg = CTkMessagebox(
                title="Missing input",
                message=f"Please fill in the following field(s): {', '.join(missing)}",
                icon="warning",
                option_1="OK",
            )
            msg.get()
            self.focus_force()

            return

        

           

        create_task(self.category_id, self.status, title, note, priority, date)
        self.on_add()
        self.render_count()
        self.destroy()

        
        

            
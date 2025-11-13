from customtkinter import *
from services.task_service import update_task
from CTkMessagebox import CTkMessagebox
from modals.calendar_modal import DateTimePickerModal
from utils.center_modal import center_modal
class EditTaskModal(CTkToplevel):
    def __init__(self, master, task_id, title, note, priority, due_date, category_id, status, on_add):
        super().__init__(master)

        self.title(f"Edit task for {title}")
        center_modal(self, 420, 450)
        self.resizable(False, False)
        self.task_id = task_id
        self.title = title
        self.note = note
        self.priority = priority
        self.category_id = category_id
        self.status = status
        self.on_add = on_add
        self.grid_columnconfigure(0, weight=2)
        self.max_title = 50
        self.max_note =250
        self.due_date = due_date

        add_task_label = CTkLabel(self, text="Edit task", font=("Poppins", 18, "bold"))
        add_task_label.grid(row=0, column=0, sticky="ew", pady=(10,0 ))

        self.title_frame = CTkFrame(self, fg_color="transparent")
        self.title_frame.grid(row=1, column=0, padx=20, pady=10, sticky="ew")
        self.title_frame.grid_columnconfigure(0, weight=1)
        self.title_label = CTkLabel(self.title_frame, text="Edit Title:")
        self.title_label.grid(row=0, column=0, sticky="w")
        self.title_entry = CTkEntry(self.title_frame, placeholder_text="Enter title")
        self.title_entry.insert(0, title)
        self.title_entry.grid(row=1, column=0, sticky="ew")
        self.title_entry.bind("<KeyRelease>", self.update_title_counter)
        self.title_counter = CTkLabel(self.title_frame, text=f"{len(title)}/{self.max_title}")
        self.title_counter.grid(row=2, column=0, sticky="w")

        self.note_frame = CTkFrame(self, fg_color="transparent")
        self.note_frame.grid(row=2, column=0, padx=20, pady=10, sticky="ew")
        self.note_frame.grid_columnconfigure(0, weight=1)
        self.note_label = CTkLabel(self.note_frame, text="Edit Note:")
        self.note_label.grid(row=0, column=0, sticky="w")
        self.note_entry = CTkTextbox(self.note_frame, height=100)
        self.note_entry.insert("1.0", note)
        self.note_entry.grid(row=1, column=0, sticky="ew")
        self.note_entry.bind("<KeyRelease>", self.update_note_counter)
        self.note_counter = CTkLabel(self.note_frame, text=f"{len(note)}/{self.max_note}")
        self.note_counter.grid(row=2, column=0, sticky="w")

        self.bottom_frame = CTkFrame(self, fg_color="transparent")
        self.bottom_frame.grid(row=3, column=0, padx=20, pady=10, sticky="ew")
        self.bottom_frame.grid_columnconfigure(0, weight=1)
        self.bottom_frame.grid_columnconfigure(1, weight=1)

        self.priority_frame = CTkFrame(self.bottom_frame, fg_color="transparent")
        self.priority_frame.grid(row=0, column=0, sticky="w")
        self.priority_label = CTkLabel(self.priority_frame, text="Edit Priority:")
        self.priority_label.grid(row=0, column=0, sticky="w")
        self.priority_entry = CTkOptionMenu(self.priority_frame, values=["low", "medium", "high"], width=182)
        self.priority_entry.set(priority)
        self.priority_entry.grid(row=1, column=0, sticky="ew")

        # -- DATE DATA --

        #

        self.date_frame = CTkFrame(self.bottom_frame, fg_color="transparent")
        self.date_frame.grid(row=0, column=1, stick="e")
        self.date_label = CTkLabel(self.date_frame, text="Edit Date:")
        self.date_label.grid(row=0, column=0, sticky="w")
        self.date_entry = CTkEntry(self.date_frame, placeholder_text="YYYY-MM-DD", width=182)
        self.date_entry.grid(row=1, column=0, sticky="ew")
        self.date_entry.insert(0, self.due_date)
        self.date_entry.bind("<Key>", lambda e: "break")
        self.date_entry.bind("<Button-1>", self.open_modal)

        CTkButton(self, text="Save Changes", command=self.save_task).grid(row=4, column=0, padx=20, pady=(20,10))



    def update_title_counter(self, event=None):
        text = self.title_entry.get().strip()

        if len(text) > self.max_title:
            self.title_entry.delete(self.max_title, "end")
        self.title_counter.configure(text=f"{len(text)} / {self.max_title}")
    

    def update_note_counter(self, event=None):
        text = self.note_entry.get("1.0", "end-1c")

        if len(text) > self.max_note:
            self.note_entry.delete("1.0", "end")
            self.note_entry.insert("1.0", text[:self.max_note])
        self.note_counter.configure(text=f"{len(text)}/{self.max_note}")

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
        due_date = self.date_entry.get()

        missing = []

        if not title:
            missing.append("Title")
        if not due_date:
            missing.append("Date")

        if missing:
            msg = CTkMessagebox(
                title="Missing input",
                message="Please fill in the following field(s): " + ", ".join(missing),
                icon="warning",
                option_1="OK",
                button_color="#2a2a2a",
            )
            msg.get()
            self.focus_force()
            return

        update_task(self.task_id, title, note, priority, due_date, self.category_id, self.status)
        self.on_add()
        self.destroy()
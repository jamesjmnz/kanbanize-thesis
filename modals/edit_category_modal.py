from customtkinter import *
from services.base_service import load_data, load_emoji
from services.category_service import edit_category
from CTkMessagebox import CTkMessagebox
from utils.center_modal import center_modal

class EditCategoryModal(CTkToplevel):
    def __init__(self, master, category_id, emoji, category_title, refresh_header, on_add):
        super().__init__(master)
        self.transient(master)
        self.grab_set()
        self.title(f"Edit category for {category_title}")
        center_modal(self, 400, 350)
        self.resizable(False, False)
        self.category_id = category_id
        self.emoji = emoji
        self.category_title = category_title
        self.refresh_header = refresh_header
        self.on_add = on_add
        self.max_emoji = 1
        self.max_title = 50
        self.grid_columnconfigure(0, weight=1)

        CTkLabel(self, text="Edit Category", font=("Poppins", 18)).grid(row=0, column=0, sticky="ew", padx=20, pady=10)

        self.emoji_frame = CTkFrame(self, fg_color="transparent")
        self.emoji_frame.grid(row=1, column=0, sticky="ew", padx=20, pady=10)
        self.emoji_frame.grid_columnconfigure(0, weight=1)
        self.emoji_label = CTkLabel(self.emoji_frame, text="Enter emoji:", font=("Poppins", 14))
        self.emoji_label.grid(row=0, column=0, sticky="w")
        self.emoji_entry = CTkEntry(self.emoji_frame, placeholder_text="Enter emoji: ")
        self.emoji_entry.insert(0, emoji)
        self.emoji_entry.grid(row=1, column=0, sticky="ew")
        self.emoji_entry.bind("<KeyRelease>", self.update_emoji_counter)
        self.emoji_counter = CTkLabel(self.emoji_frame, text=f"{len(emoji)}/{self.max_emoji}")
        self.emoji_counter.grid(row=2, column=0, sticky="w")

        self.title_frame = CTkFrame(self, fg_color="transparent")
        self.title_frame.grid(row=2, column=0, sticky="ew", padx=20, pady=10)
        self.title_frame.grid_columnconfigure(0, weight=1)
        self.title_label = CTkLabel(self.title_frame, text="Enter title:", font=("Poppins", 14))
        self.title_label.grid(row=0, column=0, sticky="w")
        self.title_entry = CTkEntry(self.title_frame, placeholder_text="Enter title: ")
        self.title_entry.insert(0, category_title)
        self.title_entry.grid(row=1, column=0, sticky="ew")
        self.title_entry.bind("<KeyRelease>", self.update_title_counter)
        self.title_counter = CTkLabel(self.title_frame, text=f"{len(category_title)}/{self.max_title}")
        self.title_counter.grid(row=2, column=0, sticky="w")

        CTkButton(self, text="Save changes", command=self.save).grid(row=3, column=0, padx=20, pady=10, sticky="ew")


    def update_emoji_counter(self, event=None):
        text = self.emoji_entry.get()

        if len(text) > self.max_emoji:
            self.emoji_entry.delete(self.max_emoji, "end")
        self.emoji_counter.configure(text=f"{len(text)}/{self.max_emoji}")

    def update_title_counter(self, event=None):
        text = self.title_entry.get()

        if len(text) > self.max_title:
            self.title_entry.delete(self.max_title, "end")
        self.title_counter.configure(text=f"{len(text)}/{self.max_title}")
    
    def save(self):
        emoji = self.emoji_entry.get().strip()
        title = self.title_entry.get().strip()
        load_emojis = load_emoji()
        emojis = load_emojis["emojis"]

        missing = []
        if not emoji:
            missing.append("Emoji")
        if not title:
            missing.append("Title")
        if missing:
            msg = CTkMessagebox(
                title="Missing Input",
                message=f"Please fill in the following field(s): {', '.join(missing)}",
                icon="warning",
                option_1="OK",
                button_color=("#2a2a2a"),
            )
            msg.get()
            self.focus_force()
            return
        if emoji not in emojis:
            msg = CTkMessagebox(title="Invalid Input", message="Please enter a valid emoji", option_1="Continue", button_color=("#2a2a2a"))
            msg.get()
            self.focus_force()
            return
            
        edit_category(self.category_id, emoji, title)
        self.destroy()
        self.refresh_header()
        self.on_add()


        
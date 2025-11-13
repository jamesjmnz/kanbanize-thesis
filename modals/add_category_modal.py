from customtkinter import *
from services.category_service import add_category
from services.base_service import load_data, load_emoji
from CTkMessagebox import CTkMessagebox
from utils.center_modal import center_modal
import uuid
class AddCategoryModal(CTkToplevel):
    def __init__(self, master, set_active_creator):
        super().__init__(master)
        self.transient(master)
        self.grab_set()
        self.title("Add Category")
        center_modal(self, 400, 350)
        self.resizable(False, False)
        self.set_active_creator = set_active_creator
        self.grid_columnconfigure(0, weight=1)
        self.max_emoji = 1
        self.max_title = 50


        CTkLabel(self, text="Add Category", font=("Poppins", 18, "bold")).grid(row=0, column=0, stick="ew")

        emoji_frame = CTkFrame(self, fg_color="transparent")
        emoji_frame.grid(row=1, column=0, sticky="ew", padx=20, pady=10)
        emoji_frame.grid_columnconfigure(0, weight=1)
        self.emoji_label = CTkLabel(emoji_frame, text="Add Emoji", font=("Poppins", 14))
        self.emoji_label.grid(row=0, column=0, sticky="w")
        self.emoji_entry = CTkEntry(emoji_frame, placeholder_text="Pick an emoji like 🔥, 📚, 💼...")
        self.emoji_entry.grid(row=1, column=0, sticky="ew")
        self.emoji_counter = CTkLabel(emoji_frame, text=f"0/{self.max_emoji}")
        self.emoji_counter.grid(row=2, column=0, sticky="w")
        self.emoji_entry.bind("<KeyRelease>", self.update_emoji_counter)
        self.emoji_entry.bind("<<Paste>>", self.update_emoji_counter)
        self.emoji_entry.bind("<<Cut>>", self.update_emoji_counter)



        title_frame = CTkFrame(self, fg_color="transparent")
        title_frame.grid(row=2, column=0, sticky="ew", padx=20, pady=10)
        title_frame.grid_columnconfigure(0, weight=1)
        self.title_label = CTkLabel(title_frame, text="Add Title", font=("Poppins", 14))
        self.title_label.grid(row=0, column=0, sticky="w")
        self.title_entry = CTkEntry(title_frame, placeholder_text="What category do you want to create?")
        self.title_entry.grid(row=1, column=0, sticky="ew")
        self.title_entry.bind("<KeyRelease>", self.update_title_counter)
        self.title_counter = CTkLabel(title_frame, text=f"0/{self.max_title}")
        self.title_counter.grid(row=2, column=0, sticky="w")

        

        CTkButton(self, text="Add Category", command=self.save_task).grid(row=3, column=0, sticky="ew",padx=20, pady=10)

    

    
    def update_emoji_counter(self, event=None):
        text = self.emoji_entry.get()

        if len(text) > self.max_emoji:
            self.emoji_entry.delete(self.max_emoji, "end")
        self.emoji_counter.configure(text=f"{len(text)}/{self.max_emoji}")

    def update_title_counter(self, evnet=None):
        text = self.title_entry.get()

        if len(text) > self.max_title:
            self.title_entry.delete(self.max_title, "end")
        self.title_counter.configure(text=f"{len(text)}/{self.max_title}")


    def save_task(self):
        id = uuid.uuid4()
        title = self.title_entry.get()
        emoji = self.emoji_entry.get()
        emojis_first = load_emoji()
        emojis = emojis_first["emojis"]
        data = load_data()
        missing = []


        if not emoji:
            missing.append("Emoji")
            msg5 = CTkMessagebox(title="Emoji Field", message="Please input valid emoji.", icon="warning", option_1="Continue")
            msg5.get()
            self.focus_force()
            return

        if not title:
            missing.append("Title")
        
        if len(emoji) >=1:
            if emoji not in emojis:
                msg2 = CTkMessagebox(title="Emoji Field", message="Please input valid emoji.", icon="warning", option_1="Continue")
                msg2.get()
                self.focus_force()
               
                return

        if missing:
            msg = CTkMessagebox(title="Missing Input", message=f"Please fill in the following field(s): {', '.join(missing)}", icon="warning", option_1="OK", button_color=("#2a2a2a"))
            msg.get()
            self.focus_force()
            return

        for category_id, category_data in data.items():
            if category_data.get("title") == title:
               msg = CTkMessagebox(title="Existing Title", message=f"The title '{title}' already exists.", icon="warning", option_1="Continue", button_color="#2a2a2a")
               msg.get()
               self.focus_force()
               return


        
        
        add_category(id, title, emoji)
        self.set_active_creator(self, str(id))
        self.destroy()
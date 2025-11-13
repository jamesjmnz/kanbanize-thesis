from customtkinter import *
from crud import add_kanban
class AddKanban(CTkToplevel):
    def __init__(self, master, category_id, on_add):
        super().__init__(master)

        self.title("Add Kanban")
        self.geometry("400x350")
        self.resizable(False, False)
        self.category_id = category_id
        self.on_add = on_add
       

        CTkLabel(self, text=f"Add Kanban on {category_id}", font=("Arial", 18, "bold")).pack(pady=10)

        self.kanban_entry = CTkEntry(self, placeholder_text="Add Column")
        self.kanban_entry.pack(padx=20, pady=10, fill="x")
        CTkButton(self, text="Add Column", command=self.save).pack(padx=20, pady=10)


    def save(self):
        kanban = self.kanban_entry.get()
        add_kanban(self.category_id, kanban)
        self.on_add()
        self.destroy()




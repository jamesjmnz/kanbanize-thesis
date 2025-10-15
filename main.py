from customtkinter import *
from data import *

class Todo(CTk):
    def __init__(self):
        super().__init__()
        self.title("Kanbanize")
        self.geometry("1920x1080")
        set_default_color_theme("blue")
        self.configure(fg_color="#1a191e")
        #grid configuration
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(1, weight=1)

        #header
        self.header = CTkFrame(self, fg_color="transparent", height=120)
        self.header.grid(row=0, column=1, sticky="ew", padx=20, pady=10)
        

        #main sidebar
        self.sidebar = CTkFrame(self, fg_color="#3E3D44", width=300)
        self.sidebar.grid(row=0, column=0, sticky="nsew", rowspan=2, padx=10, pady=10)
        self.sidebar.grid_rowconfigure(0, weight=1)
        self.sidebar.grid_columnconfigure(1, weight=1)
        self.sidebar.grid_propagate(False)

        #inner sidebar --------

        #left sidebar
        self.left_sidebar= CTkFrame(self.sidebar, fg_color="transparent", width=70)
        self.left_sidebar.grid(row=0, column=0, sticky="nsew", padx=0, pady=10)
        self.left_sidebar.grid_propagate(False)


        #right sidebar
        self.right_sidebar = CTkFrame(self.sidebar, fg_color="#1a191e",)
        self.right_sidebar.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)
        for genre in kanban_data:
            CTkButton(self.right_sidebar, text=genre).pack(padx=0, pady=5)
       

       #content
        self.length_categories = len(kanban_data["General"])
        self.genre_example = kanban_data["General"]
        self.content = CTkFrame(self, fg_color="transparent")
        self.content.grid(row=1, column=1, sticky="nsew", pady=20)
        self.content.grid_rowconfigure(0, weight=1)

        for i in range(self.length_categories):
             self.content.grid_rowconfigure(0, weight=1)
            

        #kanban in content

        for i, genre in enumerate(self.genre_example):
            self.kanban = CTkFrame(self.content, fg_color="#3e3d44", width=275, corner_radius=20)
            self.kanban.grid(row=0, column=i, sticky="nsew", padx=5, pady=10)
            self.kanban.grid_propagate(False)
            self.kanban.grid_columnconfigure(0, weight=1)
            self.header_kanban = CTkFrame(self.kanban, height=500)
            self.header_kanban.grid(row=0, column=0, sticky="ew", padx=5, pady=10)
            header = CTkLabel(self.header_kanban, text=genre)
            header.pack(padx=5, pady=5)
        
        self.add_kanban = CTkFrame(self.content, fg_color="transparent", width=200, border_color="gray", border_width=2)
        self.add_kanban.grid(row=0, column=self.length_categories + 1, padx=20, pady=10, sticky="ne")
        self.add_kanban_text = CTkLabel(self.add_kanban, text="+ Add Kanban")
        self.add_kanban_text.pack(padx=30, pady=25)

        





if __name__ == "__main__":
    app = Todo()
    app.mainloop()
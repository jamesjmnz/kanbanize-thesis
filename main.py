from customtkinter import *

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
        self.header = CTkFrame(self, fg_color="#3E3D44", height=300)
        self.header.grid(row=0, column=1, sticky="ew")
        
        self.sidebar = CTkFrame(self, fg_color="#3E3D44")
        self.sidebar.grid(row=1, column=0, sticky="nsew")

       



if __name__ == "__main__":
    app = Todo()
    app.mainloop()
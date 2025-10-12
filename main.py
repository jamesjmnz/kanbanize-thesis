from customtkinter import *

class Todo(CTk):
    def __init__(self):
        super().__init__()
        self.title("Kanbanize")
        self.geometry("1920x1080")
        set_default_color_theme("blue")
        self.configure(fg_color="#1a191e")



if __name__ == "__main__":
    app = Todo()
    app.mainloop()
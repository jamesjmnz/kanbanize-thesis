from customtkinter import *
from utils.center_modal import center_modal

class InfoModal(CTkToplevel):
    def __init__(self, master):
        super().__init__(master)
        self.transient(master)
        self.grab_set()
        self.title("About Kanbanize")
        center_modal(self, 500, 600)
        self.resizable(False, False)
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(2, weight=1)


        title_label = CTkLabel(self, text="📋 Kanbanize", font=("Poppins", 24, "bold"))
        title_label.grid(row=0, column=0, sticky="ew", padx=10, pady=(20, 0))

        subtitle_label = CTkLabel(self, text="Your personal productivity companion", font=("Poppins", 14), text_color="#888888")
        subtitle_label.grid(row=1, column=0, sticky="ew", padx=10, pady=0)

        content_frame = CTkScrollableFrame(self, fg_color="#3E3D44")
        content_frame.grid(row=2, column=0, sticky="nsew", padx=20, pady=10)
        content_frame.grid_columnconfigure(0, weight=1)

        features_label = CTkLabel(content_frame, text="✨ Features", font=("Poppins", 18, "bold"))
        features_label.grid(row=0, column=0, sticky="w", padx=20, pady=10)

        features_text = """🏠 Home Dashboard
   • Overview of all your projects
   • Quick access to recent tasks
   • Visual project summaries

📋 Kanban Board
   • Drag-and-drop task management
   • Customizable project categories
   • Priority and date sorting
   • Task creation and editing

🍅 Pomodoro Timer
   • Focused work sessions
   • Break reminders
   • Productivity tracking
   • Customizable timer settings

🎨 Customization
   • Dark theme interface
   • Emoji-based project icons
   • Flexible task organization
   • Intuitive user experience
        """

        features_content = CTkLabel(content_frame, text=features_text, font=("Poppins", 14), justify="left")
        features_content.grid(row=1, column=0, sticky="w", padx=20)

        usage_label = CTkLabel(content_frame, text="🚀 How to Use", font=("Poppins", 18, "bold"))
        usage_label.grid(row=2, column=0, sticky="w", padx=20, pady=(20, 10))

        usage_text = """1. Create a new project category using the + button
2. Add tasks to your Kanban board
3. Organize tasks by dragging between columns
4. Use Pomodoro timer for focused work sessions
5. Sort tasks by date or priority as needed
6. Edit or delete projects and tasks anytime
        """
        usage_content = CTkLabel(content_frame, text=usage_text, font=("Poppins", 14), justify="left")
        usage_content.grid(row=3, column=0, sticky="w", padx=20, pady=0)

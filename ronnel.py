from customtkinter import *

set_appearance_mode("dark")
set_default_color_theme("blue")

class PomodoroUI(CTk):
    def __init__(self):
        super().__init__()

        self.title("Pomodoro Timer")
        self.geometry("420x260")
        self.resizable(False, False)

        self.mode = "Work"
        self.work_time = 25 * 60
        self.short_break = 5 * 60
        self.long_break = 15 * 60
        self.time_left = self.work_time
        self.running = False
        self.after_id = None
        self.cycle = 0

        self.title_label = CTkLabel(self, text="Pomodoro Timer", font=("Arial", 22, "bold"))
        self.title_label.pack(pady=(15, 5))

        self.timer_display = CTkLabel(self, text="25:00", font=("Arial", 38, "bold"))
        self.timer_display.pack(pady=5)

        self.mode_label = CTkLabel(self, text="Mode: Work", font=("Arial", 18))
        self.mode_label.pack(pady=(2, 12))

        btn_frame1 = CTkFrame(self, fg_color="transparent")
        btn_frame1.pack(pady=2)

        self.work_button = CTkButton(btn_frame1, text="Work", width=90, command=lambda: self.set_mode("Work"))
        self.work_button.grid(row=0, column=0, padx=5)

        self.short_button = CTkButton(btn_frame1, text="Short Break", width=90, command=lambda: self.set_mode("Short Break"))
        self.short_button.grid(row=0, column=1, padx=5)

        self.long_button = CTkButton(btn_frame1, text="Long Break", width=90, command=lambda: self.set_mode("Long Break"))
        self.long_button.grid(row=0, column=2, padx=5)

        btn_frame2 = CTkFrame(self, fg_color="transparent")
        btn_frame2.pack(pady=8)

        self.start_button = CTkButton(btn_frame2, text="Start", width=90, command=self.start_timer)
        self.start_button.grid(row=0, column=0, padx=5)

        self.pause_button = CTkButton(btn_frame2, text="Pause", width=90, command=self.pause_timer)
        self.pause_button.grid(row=0, column=1, padx=5)

        self.reset_button = CTkButton(btn_frame2, text="Reset", width=90, command=self.reset_timer)
        self.reset_button.grid(row=0, column=2, padx=5)

        self.cycle_label = CTkLabel(self, text="Cycle 0/4", font=("Arial", 14))
        self.cycle_label.pack(pady=(10, 5))

    def start_timer(self):
        if not self.running:
            self.running = True
            self.count_down()

    def pause_timer(self):
        if self.running:
            self.running = False
            if self.after_id:
                self.after_cancel(self.after_id)
                self.after_id = None

    def reset_timer(self):
        self.pause_timer()
        self.cycle = 0
        self.set_mode("Work")
        self.update_display()

    def set_mode(self, mode):
        if self.running:
            return
        self.mode = mode
        if mode == "Work":
            self.time_left = self.work_time
        elif mode == "Short Break":
            self.time_left = self.short_break
        elif mode == "Long Break":
            self.time_left = self.long_break
        self.update_display()

    def count_down(self):
        mins = self.time_left // 60
        secs = self.time_left % 60
        self.timer_display.configure(text=f"{mins:02d}:{secs:02d}")
        self.mode_label.configure(text=f"Mode: {self.mode}")
        self.cycle_label.configure(text=f"Cycle {self.cycle}/4")

        if self.running:
            if self.time_left > 0:
                self.time_left -= 1
                self.after_id = self.after(1000, self.count_down)
            else:
                self.running = False
                self.handle_cycle_end()

    def handle_cycle_end(self):
        if self.mode == "Work":
            self.cycle += 1
            if self.cycle % 4 == 0:
                self.set_mode("Long Break")
            else:
                self.set_mode("Short Break")
        else:
            self.set_mode("Work")
        self.start_timer()

    def update_display(self):
        mins = self.time_left // 60
        secs = self.time_left % 60
        self.timer_display.configure(text=f"{mins:02d}:{secs:02d}")
        self.mode_label.configure(text=f"Mode: {self.mode}")
        self.cycle_label.configure(text=f"Cycle {self.cycle}/4")

app = PomodoroUI()
app.mainloop()
from customtkinter import *
import asyncio
import os
import threading
from desktop_notifier import DEFAULT_SOUND, DesktopNotifier, Sound


class PomodoroView:
    def __init__(self, app):
        self.app = app
        self.parent = app.pomodoro_view  # target container inside main
        self.is_running = False
        self.active_mode = "Work"
        self.work_time = 25
        self.short_break = 5
        self.long_break = 15
        self.active_time = self.work_time * 60
        self.active_color = "#1f2a44"
        self.completed_work = 0
        self.total_cycles = 4
        self.current_cycle = 0
        self.modes = ["Work", "Short Break", "Long Break"]
        self.funcs = ["Start", "Pause", "Reset"]
       
        
        self.notifier = DesktopNotifier()


        self.timer_job = None  # Store the scheduled timer callback ID
        self.build()
        self.set_mode("Work")

    # called by controller (show_pomodoro)
    def build(self):
        # layout
        self.parent.grid_columnconfigure(0, weight=1)
        self.parent.grid_rowconfigure(0, weight=1)

        self.main_frame = CTkFrame(self.parent, fg_color="#1f2a44", corner_radius=16)
        self.main_frame.grid(row=0, column=0, sticky="ns", pady=200)
        self.main_frame.grid_columnconfigure(0, weight=1)
        self.main_frame.grid_rowconfigure((0,7), weight=1)

        CTkLabel(
            self.main_frame, text="⌚️ Pomodoro Timer", font=("Poppins", 48, "bold")
        ).grid(row=1, column=0, sticky="ew", pady=(10, 0))

        self.timer_label = CTkLabel(
            self.main_frame, text=self.format_time(self.active_time), font=("Poppins", 40, "bold")
        )
        self.timer_label.grid(row=2, column=0, sticky="ew")

        self.mode_label = CTkLabel(
            self.main_frame, text=f"Mode: {self.active_mode}", font=("Poppins", 32, "bold")
        )
        self.mode_label.grid(row=3, column=0, sticky="ew")

        # mode buttons
        self.mode_frame = CTkFrame(self.main_frame, fg_color="transparent")
        self.mode_frame.grid(row=4, column=0, sticky="ew", pady=10, padx=200)
        self.mode_frame.grid_columnconfigure((0, 1, 2), weight=1)

        self.work_btn = CTkButton(self.mode_frame, fg_color="#1a191e", text="Work", command=lambda: self.set_mode("Work"))
        self.work_btn.grid(row=0, column=0, sticky="ew", padx=10)
        self.short_btn = CTkButton(self.mode_frame, fg_color="#1a191e", text="Short Break", command=lambda: self.set_mode("Short Break"))
        self.short_btn.grid(row=0, column=1, sticky="ew", padx=10)
        self.long_btn = CTkButton(self.mode_frame, fg_color="#1a191e", text="Long Break", command=lambda: self.set_mode("Long Break"))
        self.long_btn.grid(row=0, column=2, sticky="ew", padx=10)

        # control buttons
        self.func_frame = CTkFrame(self.main_frame, fg_color="transparent")
        self.func_frame.grid(row=5, column=0, sticky="ew",  pady=10, padx=200)
        self.func_frame.grid_columnconfigure((0, 1, 2), weight=1)

        self.start_btn = CTkButton(self.func_frame, text="Start", command=self.start_timer)
        self.start_btn.grid(row=0, column=0, sticky="ew", padx=10)
        self.pause_btn = CTkButton(self.func_frame, text="Pause", command=self.pause_timer)
        self.pause_btn.grid(row=0, column=1, sticky="ew", padx=10)
        self.reset_btn = CTkButton(self.func_frame, text="Reset", command=self.reset_timer)
        self.reset_btn.grid(row=0, column=2, sticky="ew", padx=10)

       


        self.cycle_label = CTkLabel(self.main_frame, text="Cycle: 0/4", font=("Poppins", 16))
        self.cycle_label.grid(row=6, column=0, sticky="ew", pady=(10,0))

      
    # -------------------- TIMER LOGIC --------------------
    def send_notification(self, title, message):
        """Send desktop notification with sound"""
        async def send_async():
            await self.notifier.send(
                title=title,
                message=message,
                sound=Sound(name="alarm.wav")  # Same as your working test
            )
        
        def send_notif():
            try:
                # Create new event loop in thread
                loop = asyncio.new_event_loop()
                asyncio.set_event_loop(loop)
                loop.run_until_complete(send_async())
                loop.close()
                print(f"✓ Notification sent: {title}")
            except Exception as e:
                print(f"✗ Notification error: {e}")
                import traceback
                traceback.print_exc()
        
        # Run notification in separate thread to avoid blocking
        threading.Thread(target=send_notif, daemon=True).start()







    
    def format_time(self, seconds):
        mins = seconds // 60
        secs = seconds % 60
        return f"{mins:02d}:{secs:02d}"

    def tick(self):
        """Timer tick - decrement and update display"""
        if not self.is_running:
            return
        
        if self.active_time > 0:
            self.active_time -= 1
            time_str = self.format_time(self.active_time)
            self.timer_label.configure(text=time_str)
            self.app.timer_label.configure(text=time_str)
            self.app.pomodoro_label2.configure(text=time_str)
            self.timer_job = self.parent.after(1000, self.tick)
        else:
            self.finish_timer()

    def finish_timer(self):
        """Handle timer completion"""
        self.is_running = False
        self.timer_job = None
        self.mode_label.configure(text=f"{self.active_mode} Finished!")
        self.enable_mode_buttons()
        
        if self.active_mode == "Work":
            self.send_notification("Work Session Complete!", "Great job! Time for a break.")
        elif self.active_mode == "Short Break":
            self.send_notification("Short Break Over!", "Lets get back to work!")
        elif self.active_mode == "Long Break":
            self.send_notification("Long Break Complete!", "You're refreshed and ready to work!")
        
        self.session_done()
        self.app.timer_frame.configure(fg_color="transparent")
        self.app.timer_label.configure(text="")
        self.app.pomodoro_frame2.configure(fg_color="transparent")
        self.app.pomodoro_label2.configure(text="")

    def set_mode(self, mode):
        self.is_running = False
        # Cancel any running timer callback
        if self.timer_job is not None:
            self.parent.after_cancel(self.timer_job)
            self.timer_job = None
        self.active_mode = mode
        if mode == "Work":
            self.active_time = self.work_time * 60
            self.active_color = "#1f2a44"
            self.main_frame.configure(fg_color=self.active_color)
        elif mode == "Short Break":
            self.active_time = self.short_break * 60
            self.active_color = "#244033"
            self.main_frame.configure(fg_color=self.active_color)
        elif mode == "Long Break":
            self.active_time = self.long_break * 60
            self.active_color = "#403024"
            self.main_frame.configure(fg_color=self.active_color)
        self.disable_mode_specific()
        self.mode_label.configure(text=f"Mode: {self.active_mode}")
        self.timer_label.configure(text=self.format_time(self.active_time))

    def start_timer(self):
        if not self.is_running:
            self.is_running = True
            self.mode_label.configure(text=f"Mode: {self.active_mode} (Running)")
            self.app.timer_frame.configure(fg_color=self.active_color)
            self.app.pomodoro_frame2.configure(fg_color=self.active_color)
            self.disable_mode_buttons()
            self.tick()

           

    def pause_timer(self):
        if not self.is_running:
            return
        self.is_running = False
        # Cancel the scheduled timer callback
        if self.timer_job is not None:
            self.parent.after_cancel(self.timer_job)
            self.timer_job = None
        self.mode_label.configure(text=f"Mode: {self.active_mode} (Paused)")
        self.disable_mode_specific()
       

    def reset_timer(self):
        self.is_running = False
        if self.timer_job is not None:
            self.parent.after_cancel(self.timer_job)
            self.timer_job = None
        self.mode_label.configure(text=f"Mode: {self.active_mode}")
        if self.active_mode == "Work":
            self.active_time = self.work_time * 60
        elif self.active_mode == "Short Break":
            self.active_time = self.short_break * 60
        elif self.active_mode == "Long Break":
            self.active_time = self.long_break * 60
        self.timer_label.configure(text=self.format_time(self.active_time))
        self.app.timer_label.configure(text="")
        self.app.timer_frame.configure(fg_color="transparent")
        self.app.pomodoro_frame2.configure(fg_color="transparent")
        self.app.pomodoro_label2.configure(text="")
        self.disable_mode_specific()
       

    # -------------------- BUTTON STATES --------------------
    def disable_mode_buttons(self):
        self.work_btn.configure(state="disabled")
        self.short_btn.configure(state="disabled")
        self.long_btn.configure(state="disabled")

    def disable_mode_specific(self):
        self.enable_mode_buttons()
        if self.active_mode == "Work":
            self.work_btn.configure(state="disabled")
        elif self.active_mode == "Short Break":
            self.short_btn.configure(state="disabled")
        elif self.active_mode == "Long Break":
            self.long_btn.configure(state="disabled")
        
    def enable_mode_buttons(self):
        self.work_btn.configure(state="normal")
        self.short_btn.configure(state="normal")
        self.long_btn.configure(state="normal")

    
    def session_done(self):
        if self.active_mode == "Work":
            self.completed_work += 1
            self.current_cycle += 1
            self.cycle_label.configure(text=f"Cycle: {self.current_cycle % 4} / {self.total_cycles}")

            if self.completed_work % 4 == 0:
                self.set_mode("Long Break")
            else:
                self.set_mode("Short Break")
        else:
            self.set_mode("Work")


    
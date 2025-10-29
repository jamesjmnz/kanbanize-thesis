from customtkinter import *
from tkcalendar import Calendar
from datetime import datetime, date
from CTkMessagebox import CTkMessagebox
import math
from utils.center_modal import center_modal


class DateTimePickerModal(CTkToplevel):
    def __init__(self, master, on_datetime_select, default_datetime = None):
        super().__init__(master)
        self.transient(master)
        self.grab_set()
        self.title("Select Date & Time")
        center_modal(self, 380, 520)
        self.resizable(False, False)
        self.configure(fg_color="#1a191e")
        self.on_datetime_select = on_datetime_select
        self.app = master
      

        # Calendar
        frame = CTkFrame(self, fg_color="transparent", corner_radius=15)
        frame.pack(padx=20, pady=(5, 10), fill="both", expand=True)

        today = datetime.now().date()
        
        print(today)

        self.cal = Calendar(
            frame,
            selectmode="day",
            date_pattern="yyyy-MM-dd",
            mindate=today,
            maxdate=date(2029, 12, 31),
            background="#2b2a30",
            disabledbackground="#2b2a30",
            bordercolor="#2b2a30",
            headersbackground="#3E3D44",
            normalbackground="#3E3D44",
            weekendbackground="#273B61",
            headersforeground="#d8d8d8",
            foreground="#f0f0f0",
            normalforeground="#f0f0f0",
            weekendforeground="#E6B77C",
            selectbackground="#0078D4",
            selectforeground="#3A7AFE",
            showweeknumbers=False,
            firstweekday="sunday",
            font=("Poppins", 13)
        )
        self.cal.pack(pady=10, fill="both", expand=True)
        self.cal.selection_set(today)

        # Time frame
        time_frame = CTkFrame(self, fg_color="transparent")
        time_frame.pack(pady=(10, 10))

        if default_datetime:
            try:
                print(f"This is the default time: {default_datetime}")
                default_dt = datetime.strptime(default_datetime, "%b %d, %Y - %I:%M %p")
                self.cal.selection_set(default_dt.date())
                print("Converted to date")
                default_hour = default_dt.strftime("%I")
                default_minute = f"{math.ceil(default_dt.minute / 5) * 5:02d}"
                if default_minute == "60":
                    default_minute == "00"
                default_ampm = default_dt.strftime("%p")
            except:
                now = datetime.now()
                default_hour = now.strftime("%I")
                default_minute = f"{math.ceil(datetime.now().minute / 5) * 5:02d}"
                if default_minute == "60":
                    default_minute == "00"
                default_ampm = datetime.now().strftime("%p")
        else:
            now = datetime.now()
            default_hour = now.strftime("%I")
            default_minute = f"{math.ceil(datetime.now().minute / 5) * 5:02d}"
            if default_minute == "60":
                default_minute == "00"
            default_ampm = datetime.now().strftime("%p")

        self.hour_menu = CTkOptionMenu(time_frame, values=[f"{i:02d}" for i in range(1, 13)], width=70)
        self.hour_menu.grid(row=1, column=0, padx=5)
        self.hour_menu.set(default_hour)

        self.minute_menu = CTkOptionMenu(time_frame, values=[f"{i:02d}" for i in range(0, 60, 5)], width=70)
        self.minute_menu.grid(row=1, column=1, padx=5)
        self.minute_menu.set(default_minute)

        self.ampm_menu = CTkOptionMenu(time_frame, values=["AM", "PM"])
        self.ampm_menu.grid(row=1, column=2, padx=5)
        self.ampm_menu.set(default_ampm)


        self.invalid_date = CTkLabel(self, text="", font=("Poppins", 12), text_color="red")
        self.invalid_date.pack(fill="x", pady=5, padx=20)

        # Confirm button
        CTkButton(
            self,
            text="Confirm",
            font=("Poppins", 14, "bold"),
            height=40,
            command=self.confirm_datetime
        ).pack(pady=(10, 15), padx=20, fill="x")

    def confirm_datetime(self):
        today = datetime.today()
        date_str = self.cal.get_date()
        hour = self.hour_menu.get()
        minute = self.minute_menu.get()
        ampm = self.ampm_menu.get()

        datetime_str = f"{date_str} {hour}:{minute} {ampm}"
        dt = datetime.strptime(datetime_str, "%Y-%m-%d %I:%M %p")
        formatted= dt.strftime("%b %d, %Y - %I:%M %p")


       
        if dt < today:
            self.invalid_date.configure(text="⚠️ Invalid Time")
            print("Invalid time")
            return



        self.on_datetime_select(formatted)
        self.destroy()


    def on_close(self):
       self.grab_release() 
       self.destroy()
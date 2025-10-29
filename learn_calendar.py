from customtkinter import *
from tkcalendar import  Calendar
from datetime import datetime


class DateTimePicker(CTk):
    def __init__(self):
        super().__init__()
        self.title("DateTime")
        self.geometry("650x580")
        set_default_color_theme("blue")
        self.configure(fg_color="#1a191e")

        frame = CTkFrame(self, fg_color="transparent", corner_radius=15)
        frame.pack(padx=20, pady=(5,10), fill="both", expand=True)

        today = datetime.now().date()
        
        self.cal = Calendar(
            frame,
            date_pattern = "yyyy-MM-dd",
            mindate=today,
            background="red", #disabledwidget
            disabledbackground="blue", #disabledwiedgetå
            foreground="#f0f0f0", #current
            normalforeground="#f0f0f0", #ye
            weekendforeground="red", #weekends
            selectforeground="green",
            showweeknumbers=False,
            firstweekday="sunday",
            font=("Poppins", 13),
            headersforeground="#f0f0f0",
        )

        self.cal.pack(pady=10, fill="both", expand=True)
        self.cal.selection_set(today)

        self.time_frame = CTkFrame(self, fg_color="transparent")
        self.time_frame.pack(pady=10)

        self.hour_menu = CTkOptionMenu(self.time_frame, values=[f"{i:02d}" for i in range(1, 13)])
        self.hour_menu.grid(row=0, column=0, padx=5)
        self.hour_menu.set(f"{datetime.now().hour:02d}")
        

        self.minute_menu = CTkOptionMenu(self.time_frame, values=[f"{i:02d}" for i in range(0, 65, 5)])
        self.minute_menu.grid(row=0, column=1, padx=5)
        self.minute_menu.set(f"{datetime.now().minute + 5}")

        self.maft = CTkOptionMenu(self.time_frame, values=["AM", "PM"])
        self.maft.grid(row=0, column=2, padx=5)

        CTkButton(self, text="Confirm", font=("Poppins", 13, "bold"), command=self.confirm_datetime).pack()



    

    def confirm_datetime(self):
        date_str = self.cal.get_date()
        hour = self.hour_menu.get()
        minute = self.minute_menu.get()
        maft = self.maft.get()

        datetime_str = f"{date_str} {hour}:{minute}{maft}"
        print(datetime_str)

        

if __name__ == "__main__":
    app = DateTimePicker()
    app.mainloop()
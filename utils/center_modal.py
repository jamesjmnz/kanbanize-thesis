def center_modal(modal, width, height):



    screen_width = modal.winfo_screenwidth()
    screen_height = modal.winfo_screenheight()


    x = (screen_width - width) // 2
    y = (screen_height - height) // 2


    modal.geometry(f"{width}x{height}+{x}+{y}")
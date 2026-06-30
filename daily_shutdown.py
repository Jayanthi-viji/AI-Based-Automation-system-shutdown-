import time
import os
from datetime import datetime
import tkinter as tk

# Set daily forced shutdown time here
TARGET_HOUR = 10    # Example: 5 PM
TARGET_MINUTE = 23 # Example: 30 minutes

def shutdown_system():
    os.system("shutdown /s /t 1")

def show_shutdown_popup():
    root = tk.Tk()
    root.title("Daily Forced Shutdown")
    root.geometry("400x200")
    root.resizable(False, False)
    root.attributes('-topmost', True)

    countdown = [30]  # 30 seconds countdown

    tk.Label(
        root,
        text="Daily Forced Shutdown!",
        font=("Arial", 14, "bold"),
        fg="red"
    ).pack(pady=15)

    msg = tk.Label(
        root,
        text=f"System will shutdown in {countdown[0]} seconds.",
        font=("Arial", 11)
    )
    msg.pack()

    def update_countdown():
        countdown[0] -= 1
        msg.config(
            text=f"System will shutdown in {countdown[0]} seconds."
        )

        if countdown[0] <= 0:
            root.destroy()
            shutdown_system()
        else:
            root.after(1000, update_countdown)

    def cancel_shutdown():
        root.destroy()

    btn_frame = tk.Frame(root)
    btn_frame.pack(pady=20)

    tk.Button(
        btn_frame,
        text="Cancel",
        bg="green",
        fg="white",
        command=cancel_shutdown
    ).pack(side="left", padx=15)

    tk.Button(
        btn_frame,
        text="Shutdown Now",
        bg="red",
        fg="white",
        command=lambda: (
            root.destroy(),
            shutdown_system()
        )
    ).pack(side="right", padx=15)

    root.after(1000, update_countdown)
    root.mainloop()


while True:
    now = datetime.now()

    if now.hour == TARGET_HOUR and now.minute == TARGET_MINUTE:
        show_shutdown_popup()
        break

    time.sleep(10)
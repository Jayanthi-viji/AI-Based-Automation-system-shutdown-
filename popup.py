import tkinter as tk
import time

last_activity = time.time()

def on_activity(*args):
    global last_activity
    last_activity = time.time()

def show_popup(on_continue, on_shutdown):
    root = tk.Tk()
    root.title("System Idle Warning")
    root.geometry("400x200")
    root.resizable(False, False)
    root.attributes('-topmost', True)

    countdown = [120]

    tk.Label(root, text="No Activity Detected!",
             font=("Arial", 14, "bold"), fg="red").pack(pady=15)

    msg = tk.Label(root,
                   text=f"System will shutdown in {countdown[0]} seconds.",
                   font=("Arial", 11))
    msg.pack()

    def update_countdown():
        countdown[0] -= 1
        msg.config(text=f"System will shutdown in {countdown[0]} seconds.")
        if countdown[0] <= 0:
            root.destroy()
            on_shutdown()
        else:
            root.after(1000, update_countdown)

    def continue_working():
        on_activity()
        root.destroy()
        on_continue()

    btn_frame = tk.Frame(root)
    btn_frame.pack(pady=20)

    tk.Button(btn_frame, text="Continue Working",
              bg="green", fg="white", font=("Arial", 11),
              command=continue_working).pack(side="left", padx=15)

    tk.Button(btn_frame, text="Shutdown Now",
              bg="red", fg="white", font=("Arial", 11),
              command=lambda: (root.destroy(),
                               on_shutdown())).pack(side="right", padx=15)

    root.after(1000, update_countdown)
    root.mainloop()

if __name__== "__main__":
    show_popup(
        on_continue=lambda: print("Continued."),
        on_shutdown=lambda: print("Shutdown.")
    )
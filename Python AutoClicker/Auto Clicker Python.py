import time
import threading
import tkinter as tk
from tkinter import ttk
import win32api
import win32con

def start_clicking():
    cps = cps_var.get()
    duration = duration_var.get()
    interval = 1/ (10*cps)

    def clicker():
        end_time = time.time() + duration
        while time.time() < end_time:
            win32api.mouse_event(win32con.MOUSEEVENTF_LEFTDOWN, 0, 0, 0)
            win32api.mouse_event(win32con.MOUSEEVENTF_LEFTUP, 0, 0, 0)
            time.sleep(interval)
        root.after(0, lambda: status_label.config(text="Done!"))
        root.after(0, lambda: start_button.config(state="normal"))

    status_label.config(text="Clicking...")
    start_button.config(state="disabled")
    threading.Thread(target=clicker).start()

# GUI setup
root = tk.Tk()
root.title("Auto Clicker")
root.geometry("200x200")

ttk.Label(root, text="Clicks Per Second:").pack()
cps_var = tk.IntVar(value=30)
ttk.Scale(root, from_=1, to=60, variable=cps_var, orient="horizontal").pack()

ttk.Label(root, text="Duration (seconds):").pack()
duration_var = tk.IntVar(value=1)
ttk.Scale(root, from_=1, to=10, variable=duration_var, orient="horizontal").pack()

start_button = ttk.Button(root, text="Start Clicking", command=start_clicking)
start_button.pack(pady=10)

status_label = ttk.Label(root, text="")
status_label.pack()

root.mainloop()

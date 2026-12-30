from tkinter import *
from tkinter import messagebox

root = Tk()
root.title("Countdown Timer")
root.geometry("400x350")

job = None

def countdown(seconds):
    global job

    minutes, secs = divmod(seconds, 60)

    result.config(text=f"{minutes:02d}:{secs:02d}")

    if seconds > 0:
        job = root.after(1000, countdown, seconds - 1)
    else:
        job = None
        messagebox.showinfo("Timer", "Time is up!")

def start():
    global job

    if job is not None:
        return

    try:
        seconds = int(entry.get())

        if seconds > 0:
            countdown(seconds)
        else:
            messagebox.showerror("Error", "Enter positive seconds")

    except ValueError:
        messagebox.showerror("Error", "Enter a number")

def reset():
    global job

    if job is not None:
        root.after_cancel(job)
        job = None

    result.config(text="00:00")

Label(root, text="Countdown Timer",
      font=("Arial", 25)).pack(pady=15)

Label(root, text="Enter Time in Seconds").pack()

entry = Entry(root, font=("Arial", 15))
entry.pack(pady=10)

result = Label(root, text="00:00",
               font=("Arial", 50))
result.pack(pady=15)

Button(root, text="Start",
       command=start).pack(pady=5)

Button(root, text="Reset",
       command=reset).pack(pady=5)

root.mainloop()

from tkinter import *
import time

root = Tk()
root.title("Digital Clock")
root.geometry("500x250")
root.config(bg="black")

def update_clock():
    current_time = time.strftime("%I:%M:%S %p")
    clock.config(text=current_time)
    date.config(text=time.strftime("%d-%m-%Y"))

    root.after(1000, update_clock)

Label(root, text="Digital Clock",
      font=("Arial", 25),
      bg="black", fg="white").pack(pady=15)

clock = Label(root, font=("Arial", 45),
              bg="black", fg="cyan")
clock.pack(pady=10)

date = Label(root, font=("Arial", 20),
             bg="black", fg="white")
date.pack()

update_clock()

root.mainloop()
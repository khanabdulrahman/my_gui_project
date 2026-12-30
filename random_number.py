from tkinter import *
import random

root = Tk()
root.title("Random Number Generator")
root.geometry("400x350")

def generate50():
    number = random.randint(1, 50)
    result.config(text=number)

def generate100():
    number = random.randint(1, 100)
    result.config(text=number)

Label(root, text="Random Number Generator",
      font=("Arial", 18)).pack(pady=20)

result = Label(root, text="0",
               font=("Arial", 50))
result.pack(pady=20)

Button(root, text="Generate 1 to 50",
       command=generate50).pack(pady=10)

Button(root, text="Generate 1 to 100",
       command=generate100).pack(pady=10)

root.mainloop()
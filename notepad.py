from tkinter import *
from tkinter import filedialog

root = Tk()
root.title("My Notepad")
root.geometry("600x500")

def new_file():
    text.delete("1.0", END)

def open_file():
    file = filedialog.askopenfilename()

    if file:
        with open(file, "r", encoding="utf-8") as f:
            text.delete("1.0", END)
            text.insert(END, f.read())

def save_file():
    file = filedialog.asksaveasfilename(
        defaultextension=".txt"
    )

    if file:
        with open(file, "w", encoding="utf-8") as f:
            f.write(text.get("1.0", "end-1c"))

menu = Menu(root)
root.config(menu=menu)

file_menu = Menu(menu, tearoff=0)
menu.add_cascade(label="File", menu=file_menu)

file_menu.add_command(label="New", command=new_file)
file_menu.add_command(label="Open", command=open_file)
file_menu.add_command(label="Save", command=save_file)
file_menu.add_command(label="Exit", command=root.destroy)

text = Text(root, font=("Arial", 15))
text.pack(fill=BOTH, expand=True)

root.mainloop()
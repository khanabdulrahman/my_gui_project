from tkinter import *

root = Tk()
root.title("To-Do List")
root.geometry("400x450")

def add_task():
    task = entry.get().strip()

    if task:
        tasks.insert(END, task)
        entry.delete(0, END)

def delete_task():
    selected = tasks.curselection()

    if selected:
        tasks.delete(selected[0])

def complete_task():
    selected = tasks.curselection()

    if selected:
        index = selected[0]
        task = tasks.get(index)

        if not task.startswith("Done: "):
            tasks.delete(index)
            tasks.insert(index, "Done: " + task)

Label(root, text="My To-Do List",
      font=("Arial", 25)).pack(pady=15)

entry = Entry(root, width=30,
              font=("Arial", 14))
entry.pack(pady=10)

Button(root, text="Add Task",
       command=add_task).pack(pady=5)

tasks = Listbox(root, width=35,
                height=10, font=("Arial", 12))
tasks.pack(pady=10)

Button(root, text="Complete Task",
       command=complete_task).pack(pady=5)

Button(root, text="Delete Task",
       command=delete_task).pack(pady=5)

root.mainloop()
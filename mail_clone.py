from tkinter import *
from tkinter import messagebox

root = Tk()
root.title("Mail Clone")
root.geometry("550x600")

def send_mail():
    receiver = email.get()
    title = subject.get()
    msg = message.get("1.0", "end-1c")

    if receiver and title and msg:
        sent.insert(END, receiver + " | " + title)

        messagebox.showinfo(
            "Success", "Demo message sent!"
        )

        email.delete(0, END)
        subject.delete(0, END)
        message.delete("1.0", END)

    else:
        messagebox.showerror(
            "Error", "Fill all details"
        )

Label(root, text="My Mail",
      font=("Arial", 30)).pack(pady=10)

Label(root, text="To:").pack()

email = Entry(root, width=50)
email.pack(pady=5)

Label(root, text="Subject:").pack()

subject = Entry(root, width=50)
subject.pack(pady=5)

Label(root, text="Message:").pack()

message = Text(root, height=8, width=50)
message.pack(pady=5)

Button(root, text="Send Mail (Demo)",
       bg="blue", fg="white",
       command=send_mail).pack(pady=10)

Label(root, text="Sent Mail",
      font=("Arial", 18)).pack()

sent = Listbox(root, width=50, height=6)
sent.pack(pady=5)

root.mainloop()
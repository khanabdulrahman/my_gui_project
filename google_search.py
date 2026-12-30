from tkinter import *
import webbrowser
from urllib.parse import quote_plus

root = Tk()
root.title("Google Search")
root.geometry("500x300")

def search():
    query = entry.get().strip()

    if query:
        url = "https://www.google.com/search?q=" + quote_plus(query)
        webbrowser.open(url)

Label(root, text="Google",
      font=("Arial", 40),
      fg="blue").pack(pady=20)

entry = Entry(root, width=35,
              font=("Arial", 15))
entry.pack(pady=10)

Button(root, text="Google Search",
       command=search).pack(pady=10)

root.mainloop()
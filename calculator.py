from tkinter import *

root = Tk()
root.title("Calculator")
root.geometry("350x400")

def calculate(op):
    try:
        a = float(num1.get())
        b = float(num2.get())

        if op == "+":
            ans = a + b
        elif op == "-":
            ans = a - b
        elif op == "*":
            ans = a * b
        elif op == "/":
            ans = a / b

        result.config(text=ans)

    except (ValueError, ZeroDivisionError):
        result.config(text="Error")

Label(root, text="Calculator",
      font=("Arial", 25)).pack(pady=15)

Label(root, text="First Number").pack()
num1 = Entry(root)
num1.pack(pady=5)

Label(root, text="Second Number").pack()
num2 = Entry(root)
num2.pack(pady=5)

Button(root, text="+", width=15,
       command=lambda: calculate("+")).pack(pady=3)

Button(root, text="-", width=15,
       command=lambda: calculate("-")).pack(pady=3)

Button(root, text="×", width=15,
       command=lambda: calculate("*")).pack(pady=3)

Button(root, text="÷", width=15,
       command=lambda: calculate("/")).pack(pady=3)

result = Label(root, text="Result",
               font=("Arial", 25))
result.pack(pady=15)

root.mainloop()
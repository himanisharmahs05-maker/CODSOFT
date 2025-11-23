import tkinter as tk
from tkinter import messagebox


def solve():
    try:
        a = float(first_num.get())
        b = float(second_num.get())
        op = selected_operator.get()

        if op == "+":
            ans = a + b
        elif op == "-":
            ans = a - b
        elif op == "*":
            ans = a * b
        elif op == "/":
            if b == 0:
                messagebox.showerror("Oops!", "Can't divide by zero.")
                return
            ans = a / b
        else:
            messagebox.showerror("Error", "Select an operator first!")
            return

        output_label.config(text=f"Result: {ans}")

    except ValueError:
        messagebox.showwarning("Invalid Input", "Enter numbers only!")



app = tk.Tk()
app.title("Simple Calculator")


tk.Label(app, text="First Number:").grid(row=0, column=0)
first_num = tk.Entry(app)
first_num.grid(row=0, column=1)

tk.Label(app, text="Second Number:").grid(row=1, column=0)
second_num = tk.Entry(app)
second_num.grid(row=1, column=1)


tk.Label(app, text="Operation:").grid(row=2, column=0)
selected_operator = tk.StringVar()
dropdown = tk.OptionMenu(app, selected_operator, "+", "-", "*", "/")
dropdown.grid(row=2, column=1)


btn = tk.Button(app, text="Calculate", command=solve)
btn.grid(row=3, column=0, columnspan=2, pady=8)


output_label = tk.Label(app, text="Result: ")
output_label.grid(row=4, column=0, columnspan=2)

app.mainloop()

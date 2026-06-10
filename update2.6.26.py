import tkinter as tk

# -------------------------------
# Python Calculator Project
# Features:
# 1. Equation display area (screen)
# 2. Clickable buttons for numbers & operations
# 3. Core operations: +, -, *, /
# 4. Execute calculations (=) and clear (C)
# -------------------------------

# Function to update expression in the text entry box
def press(num):
    global expression
    expression += str(num)
    equation.set(expression)

# Function to evaluate the final expression
def equalpress():
    try:
        global expression
        total = str(eval(expression))  # Seamless execution of math
        equation.set(total)
        expression = total
    except:
        equation.set(" error ")
        expression = ""

# Function to clear the contents of text entry box
def clear():
    global expression
    expression = ""
    equation.set("")

# Main GUI window
if __name__ == "__main__":
    gui = tk.Tk()
    gui.title("Python Calculator")
    gui.geometry("300x350")

    expression = ""
    equation = tk.StringVar()

    # Equation display area (screen)
    expression_field = tk.Entry(gui, textvariable=equation, font=('Arial', 18), bd=10, relief="sunken")
    expression_field.grid(columnspan=4, ipadx=8, ipady=8)

    # Clickable buttons layout
    buttons = [
        ('7',1,0), ('8',1,1), ('9',1,2), ('+',1,3),
        ('4',2,0), ('5',2,1), ('6',2,2), ('-',2,3),
        ('1',3,0), ('2',3,1), ('3',3,2), ('*',3,3),
        ('C',4,0), ('0',4,1), ('=',4,2), ('/',4,3),
    ]

    for (text, row, col) in buttons:
        if text == "=":
            btn = tk.Button(gui, text=text, fg="white", bg="green",
                            command=equalpress, height=2, width=7)
        elif text == "C":
            btn = tk.Button(gui, text=text, fg="white", bg="red",
                            command=clear, height=2, width=7)
        else:
            btn = tk.Button(gui, text=text, fg="black", bg="lightgray",
                            command=lambda t=text: press(t), height=2, width=7)
        btn.grid(row=row, column=col, padx=5, pady=5)

    gui.mainloop()

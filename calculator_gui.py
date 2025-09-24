import tkinter as tk

# ----------------- History list -----------------
history = []  # Stores all calculations

# ----------------- Functions -----------------
def button_click(value):
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(0, current + str(value))

def clear():
    entry.delete(0, tk.END)

def calculate():
    try:
        expr = entry.get()
        result = eval(expr)
        entry.delete(0, tk.END)
        entry.insert(0, result)
        # Save to history
        history.append(f"{expr} = {result}")
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

def show_history():
    history_window = tk.Toplevel(root)
    history_window.title("Calculation History")
    history_window.geometry("300x400")
    
    if not history:
        tk.Label(history_window, text="No calculations yet.", font=('Arial', 14)).pack(pady=20)
    else:
        for record in history:
            tk.Label(history_window, text=record, font=('Arial', 14)).pack(anchor='w', padx=10)

# ----------------- Main Window -----------------
root = tk.Tk()
root.title("GUI Calculator")
root.geometry("400x600")  # Increased height for new buttons

# Entry box to show numbers and results
entry = tk.Entry(root, width=20, font=('Arial', 24), borderwidth=2, relief="ridge")
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

# ----------------- Buttons -----------------
buttons = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('0', 4, 0), ('C', 4, 1), ('=', 4, 2), ('+', 4, 3),
    ('^', 5, 0), ('%', 5, 1), ('H', 5, 2)
]

for (text, row, col) in buttons:
    if text == 'C':
        tk.Button(root, text=text, width=5, height=2, font=('Arial', 18), command=clear).grid(row=row, column=col, padx=5, pady=5)
    elif text == '=':
        tk.Button(root, text=text, width=5, height=2, font=('Arial', 18), command=calculate).grid(row=row, column=col, padx=5, pady=5)
    elif text == 'H':
        tk.Button(root, text=text, width=5, height=2, font=('Arial', 18), command=show_history).grid(row=row, column=col, padx=5, pady=5)
    else:
        # Power button uses '**' for calculation
        if text == '^':
            tk.Button(root, text=text, width=5, height=2, font=('Arial', 18), command=lambda: button_click("**")).grid(row=row, column=col, padx=5, pady=5)
        else:
            tk.Button(root, text=text, width=5, height=2, font=('Arial', 18), command=lambda t=text: button_click(t)).grid(row=row, column=col, padx=5, pady=5)

# Run the window
root.mainloop()

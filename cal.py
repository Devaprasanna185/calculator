import tkinter as tk

root = tk.Tk()
root.title("Calculator")
root.configure(bg="white")
root.resizable(False, False)


entry = tk.Entry(
    root,
    font=("Segoe UI", 20),
    bg="green",
    fg="black",
    bd=0,
    justify="right"
)
entry.grid(row=0, column=0, columnspan=4, padx=12, pady=12, ipady=10)

buttons = [
    "7", "8", "9", "/",
    "4", "5", "6", "*",
    "1", "2", "3", "-",
    "0", ".", "=", "+"
]


def press(v):
    entry.insert(tk.END, v)

def clear():
    entry.delete(0, tk.END)

def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")


row = 1
col = 0

for btn_text in buttons:
    if btn_text == "=":
        cmd = calculate
    else:
        cmd = lambda x=btn_text: press(x)

    tk.Button(
        root,
        text=btn_text,
        command=cmd,
        font=("Segoe UI", 20),
        bg="#333333" if btn_text in "+-*/" else "#4d4d4d",
        fg="white",
        bd=0,
        width=5,
        height=2
    ).grid(row=row, column=col, padx=6, pady=6)

    col += 1
    if col == 4:
        col = 0
        row += 1

tk.Button(
    root,
    text="Clear",
    command=clear,
    font=("Segoe UI", 20),
    bg="black",
    fg="white",
    bd=0,
    width=22,
    height=2
).grid(row=row, column=0, columnspan=4, pady=8)

root.mainloop()

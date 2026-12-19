import tkinter as tk

root = tk.Tk()
root.title("Calculator")
root.geometry("320x420")

entry = tk.Entry(root, font=("Arial", 24), justify="right", bd=8)
entry.pack(fill="x", padx=10, pady=10)

def click(value):
    entry.insert(tk.END, value)

def clear():
    entry.delete(0, tk.END)

def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, str(result))
    except Exception:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

frame = tk.Frame(root)
frame.pack()

buttons = [
    "7", "8", "9", "/",
    "4", "5", "6", "*",
    "1", "2", "3", "-",
    "0", ".", "=", "+",
]

for i, b in enumerate(buttons):
    if b == "=":
        cmd = calculate
    else:
        cmd = lambda x=b: click(x)
    tk.Button(frame, text=b, font=("Arial", 18), width=4, height=2,
              command=cmd).grid(row=i // 4, column=i % 4, padx=3, pady=3)

tk.Button(root, text="C", font=("Arial", 18), bg="tomato",
          command=clear).pack(fill="x", padx=10, pady=5)

root.mainloop()
import tkinter as tk
from tkinter import messagebox
import hashlib

# Set password
PASSWORD_HASH = hashlib.sha256(
    "Revathi@123".encode()
).hexdigest()

def login():
    entered_password = password_entry.get()

    entered_hash = hashlib.sha256(
        entered_password.encode()
    ).hexdigest()

    if entered_hash == PASSWORD_HASH:
        messagebox.showinfo("Success", "Login successful!")
        root.destroy()

        import gui

    else:
        messagebox.showerror(
            "Error", "Incorrect password!"
        )

root = tk.Tk()
root.title("CNS Login")
root.geometry("350x200")

tk.Label(
    root,
    text="CNS TEXT ENCRYPTION",
    font=("Arial", 16, "bold")
).pack(pady=15)

tk.Label(root, text="Enter Password").pack()

password_entry = tk.Entry(root, show="*")
password_entry.pack(pady=10)

tk.Button(
    root,
    text="Login",
    command=login
).pack(pady=10)

root.mainloop()
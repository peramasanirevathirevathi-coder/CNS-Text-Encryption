
import tkinter as tk
from tkinter import messagebox
from cryptography.fernet import Fernet, InvalidToken

# Load secret key
with open("secret.key", "rb") as file:
    key = file.read()

fernet = Fernet(key)

# Encryption function
def encrypt_text():
    message = input_box.get("1.0", tk.END).strip()

    if not message:
        messagebox.showwarning("Warning", "Please enter a message!")
        return

    encrypted = fernet.encrypt(message.encode()).decode()

    output_box.delete("1.0", tk.END)
    output_box.insert(tk.END, encrypted)


# Decryption function
def decrypt_text():
    message = input_box.get("1.0", tk.END).strip()

    if not message:
        messagebox.showwarning("Warning", "Please enter encrypted text!")
        return

    try:
        decrypted = fernet.decrypt(message.encode()).decode()

        output_box.delete("1.0", tk.END)
        output_box.insert(tk.END, decrypted)

    except InvalidToken:
        messagebox.showerror(
            "Error", "Invalid encrypted message or wrong key!"
        )


# Clear function
def clear_text():
    input_box.delete("1.0", tk.END)
    output_box.delete("1.0", tk.END)


# Main window
root = tk.Tk()
root.title("CNS Text Encryption and Decryption")
root.geometry("600x500")
root.configure(bg="#eaf2f8")

# Heading
heading = tk.Label(
    root,
    text="CNS TEXT ENCRYPTION",
    font=("Arial", 20, "bold"),
    bg="#eaf2f8",
    fg="#154360"
)
heading.pack(pady=20)

# Input label
tk.Label(
    root, text="Enter Your Message:",
    font=("Arial", 12, "bold"), bg="#eaf2f8"
).pack()

# Input box
input_box = tk.Text(root, height=5, width=60)
input_box.pack(pady=10)

# Buttons
button_frame = tk.Frame(root, bg="#eaf2f8")
button_frame.pack(pady=10)

tk.Button(
    button_frame, text="Encrypt",
    command=encrypt_text, bg="#2874a6",
    fg="white", width=12
).grid(row=0, column=0, padx=5)

tk.Button(
    button_frame, text="Decrypt",
    command=decrypt_text, bg="#239b56",
    fg="white", width=12
).grid(row=0, column=1, padx=5)

tk.Button(
    button_frame, text="Clear",
    command=clear_text, bg="#d68910",
    fg="white", width=12
).grid(row=0, column=2, padx=5)

# Output label
tk.Label(
    root, text="Output:",
    font=("Arial", 12, "bold"), bg="#eaf2f8"
).pack()

# Output box
output_box = tk.Text(root, height=5, width=60)
output_box.pack(pady=10)

# Exit button
tk.Button(
    root, text="Exit",
    command=root.destroy, bg="#c0392b",
    fg="white", width=12
).pack(pady=10)

root.mainloop()

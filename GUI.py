import string
import random
import tkinter as tk
from tkinter import messagebox

def generate_password():
    try:
        length = int(length_entry.get())
        if length <= 0:
            raise ValueError
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a positive number for length.")
        return

    characters = string.ascii_letters + string.digits + string.punctuation
    password = "".join(random.choice(characters) for _ in range(length))
    password_var.set(password)

def copy_password():
    gui.clipboard_clear()
    gui.clipboard_append(password_var.get())
    messagebox.showinfo("Copied", "Password copied to clipboard!")

# GUI window
gui = tk.Tk()
gui.title("🔐 Random Password Generator")
gui.geometry("450x250")
gui.resizable(False, False)
gui.config(bg="#1a1a2e")

title = tk.Label(gui, text="🔒 Create Strong Password", font=("Arial", 16, "bold"), bg="#1a1a2e", fg="#eaeaea")
title.pack(pady=10)

frame = tk.Frame(gui, bg="#1a1a2e")
frame.pack(pady=5)

tk.Label(frame, text="Enter Password Length:", font=("Arial", 12), bg="#1a1a2e", fg="#eaeaea").grid(row=0, column=0, padx=5)
length_entry = tk.Entry(frame, font=("Arial", 12), width=10)
length_entry.grid(row=0, column=1, padx=5)

generate_btn = tk.Button(gui, text="Generate Password", font=("Arial", 12, "bold"),
                         bg="#0f3460", fg="white", command=generate_password)
generate_btn.pack(pady=10)

password_var = tk.StringVar()
password_entry = tk.Entry(gui, textvariable=password_var, font=("Arial", 13), width=35)
password_entry.pack(pady=5)

copy_btn = tk.Button(gui, text="Copy", font=("Arial", 11, "bold"),
                      bg="#e94560", fg="white", command=copy_password)
copy_btn.pack(pady=10)

gui.mainloop()

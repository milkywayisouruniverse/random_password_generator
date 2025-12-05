import string
import random
import ttkbootstrap as tb
from ttkbootstrap.constants import *

def generate_password():
    try:
        length = int(length_entry.get())
        if length <= 0:
            raise ValueError
    except ValueError:
        tb.Messagebox.show_error("Please enter a positive number for length.", "Invalid Input")
        return

    characters = string.ascii_letters + string.digits + string.punctuation
    password = "".join(random.choice(characters) for _ in range(length))
    password_var.set(password)

def copy_password():
    gui.clipboard_clear()
    gui.clipboard_append(password_var.get())
    tb.Messagebox.show_info("Password copied to clipboard!", "Copied")

# GUI
gui = tb.Window(themename="cyborg")  # Try: "minty", "superhero", "solar", "darkly"
gui.title("🔐 Random Password Generator")
gui.geometry("460x260")

title = tb.Label(gui, text="🔒 Create Strong Password", font=("Arial", 18, "bold"))
title.pack(pady=12)

frame = tb.Frame(gui)
frame.pack(pady=8)

tb.Label(frame, text="Enter Password Length:", font=("Arial", 12)).grid(row=0, column=0, padx=5)
length_entry = tb.Entry(frame, font=("Arial", 12), width=10)
length_entry.grid(row=0, column=1, padx=5)

generate_btn = tb.Button(gui, text="Generate Password", bootstyle=PRIMARY, command=generate_password, width=25)
generate_btn.pack(pady=10)

password_var = tb.StringVar()
password_entry = tb.Entry(gui, textvariable=password_var, font=("Arial", 13), width=40)
password_entry.pack(pady=5)

copy_btn = tb.Button(gui, text="Copy", bootstyle=DANGER, command=copy_password, width=15)
copy_btn.pack(pady=10)

gui.mainloop()

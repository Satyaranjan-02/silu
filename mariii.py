import tkinter as tk
from tkinter import messagebox

def login():
    username = entry_username.get()
    password = entry_password.get()
    
    if username == "admin" and password == "password":
        messagebox.showinfo("Login", "Login successful!")
    else:
        messagebox.showerror("Login", "Invalid credentials")

root = tk.Tk()
root.title("Login Page")
root.geometry("300x200")

tk.Label(root, text="Username:").pack(pady=5)
entry_username = tk.Entry(root, width=30)
entry_username.pack(pady=5)

tk.Label(root, text="Password:").pack(pady=5)
entry_password = tk.Entry(root, width=30, show="*")
entry_password.pack(pady=5)

tk.Button(root, text="Login", command=login).pack(pady=10)

root.mainloop()
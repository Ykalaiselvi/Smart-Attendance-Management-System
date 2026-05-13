import tkinter as tk
from tkinter import messagebox

def login_window(success_callback):
    win = tk.Tk()
    win.title("Login")
    win.geometry("350x250")
    win.configure(bg="#F0F8FF")  # Light sky background

    # Title
    title = tk.Label(
        win,
        text="LOGIN",
        font=("Helvetica", 18, "bold"),
        bg="#4682B4",   # Steel blue
        fg="white",
        pady=10
    )
    title.pack(fill=tk.X)

    # Username label & entry
    tk.Label(
        win,
        text="Username",
        font=("Arial", 11, "bold"),
        bg="#F0F8FF",
        fg="#2F4F4F"
    ).pack(pady=(15, 2))

    username = tk.Entry(
        win,
        font=("Arial", 11),
        bg="#E6E6FA",
        bd=2
    )
    username.pack()

    # Password label & entry
    tk.Label(
        win,
        text="Password",
        font=("Arial", 11, "bold"),
        bg="#F0F8FF",
        fg="#2F4F4F"
    ).pack(pady=(10, 2))

    password = tk.Entry(
        win,
        show="*",
        font=("Arial", 11),
        bg="#E6E6FA",
        bd=2
    )
    password.pack()

    # Login function
    def check_login():
        if username.get() == "admin" and password.get() == "1234":
            messagebox.showinfo("Success", "Login Successful")
            win.destroy()
            success_callback()
        else:
            messagebox.showerror("Error", "Invalid Username or Password")

    # Login button
    login_btn = tk.Button(
        win,
        text="Login",
        font=("Arial", 12, "bold"),
        bg="#32CD32",     # Green
        fg="white",
        width=15,
        activebackground="#228B22",
        command=check_login
    )
    login_btn.pack(pady=20)

    win.mainloop()

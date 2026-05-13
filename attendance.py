import tkinter as tk
from tkinter import messagebox
from datetime import datetime
from database import get_connection


def attendance_window():
    win = tk.Toplevel()
    win.title("Attendance Management")
    win.geometry("450x350")
    win.configure(bg="#F5FFFA")   # Mint cream background

    # ===== Title =====
    tk.Label(
        win,
        text="Attendance Management",
        font=("Helvetica", 18, "bold"),
        bg="#20B2AA",   # Light sea green
        fg="white",
        pady=10
    ).grid(row=0, column=0, columnspan=2, sticky="ew", pady=10)

    # ===== Student ID =====
    tk.Label(
        win,
        text="Student ID",
        font=("Arial", 12, "bold"),
        bg="#F5FFFA",
        fg="#2F4F4F"
    ).grid(row=1, column=0, pady=10, padx=20, sticky="w")

    entry_id = tk.Entry(
        win,
        font=("Arial", 12),
        bg="#E0FFFF",
        bd=2
    )
    entry_id.grid(row=1, column=1, pady=10)

    # ===== Status =====
    tk.Label(
        win,
        text="Status",
        font=("Arial", 12, "bold"),
        bg="#F5FFFA",
        fg="#2F4F4F"
    ).grid(row=2, column=0, pady=10, padx=20, sticky="w")

    status_var = tk.StringVar(value="Present")

    tk.OptionMenu(
        win,
        status_var,
        "Present",
        "Absent"
    ).grid(row=2, column=1, pady=10)

    # ===== Mark Attendance =====
    def mark_attendance():
        if entry_id.get() == "":
            messagebox.showerror("Error", "Student ID required")
            return

        date = datetime.now().strftime("%Y-%m-%d")

        con = get_connection()
        cur = con.cursor()

        cur.execute("""
            INSERT INTO attendance (student_id, date, status)
            VALUES (?,?,?)
        """, (entry_id.get(), date, status_var.get()))

        con.commit()
        con.close()

        messagebox.showinfo("Success", "Attendance Marked")

    # ===== Clear Fields =====
    def clear_fields():
        entry_id.delete(0, tk.END)
        status_var.set("Present")

    # ===== Buttons =====
    tk.Button(
        win,
        text="Mark Attendance",
        font=("Arial", 12, "bold"),
        bg="#32CD32",   # Green
        fg="white",
        width=18,
        activebackground="#228B22",
        command=mark_attendance
    ).grid(row=4, column=0, pady=30)

    tk.Button(
        win,
        text="Clear",
        font=("Arial", 12, "bold"),
        bg="#1E90FF",   # Blue
        fg="white",
        width=18,
        activebackground="#104E8B",
        command=clear_fields
    ).grid(row=4, column=1, pady=30)

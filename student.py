import tkinter as tk
from tkinter import messagebox
from database import get_connection


def student_window():
    win = tk.Toplevel()
    win.title("Student Management")
    win.geometry("450x350")

    # Labels & Entries
    tk.Label(win, text="Student Management", font=("Arial", 14, "bold")).grid(row=0, column=0, columnspan=2, pady=10)

    tk.Label(win, text="Student ID").grid(row=1, column=0, pady=5)
    entry_id = tk.Entry(win)
    entry_id.grid(row=1, column=1)

    tk.Label(win, text="Name").grid(row=2, column=0, pady=5)
    entry_name = tk.Entry(win)
    entry_name.grid(row=2, column=1)

    tk.Label(win, text="Department").grid(row=3, column=0, pady=5)
    entry_dept = tk.Entry(win)
    entry_dept.grid(row=3, column=1)

    # Database Operations
    def add_student():
        if entry_id.get() == "" or entry_name.get() == "":
            messagebox.showerror("Error", "All fields required")
            return

        con = get_connection()
        cur = con.cursor()
        cur.execute(
            "INSERT INTO students VALUES (?,?,?)",
            (entry_id.get(), entry_name.get(), entry_dept.get())
        )
        con.commit()
        con.close()
        messagebox.showinfo("Success", "Student Added")

    def delete_student():
        con = get_connection()
        cur = con.cursor()
        cur.execute("DELETE FROM students WHERE id=?", (entry_id.get(),))
        con.commit()
        con.close()
        messagebox.showinfo("Success", "Student Deleted")

    def clear_fields():
        entry_id.delete(0, tk.END)
        entry_name.delete(0, tk.END)
        entry_dept.delete(0, tk.END)

    # Buttons
    tk.Button(win, text="Add Student", width=15, command=add_student).grid(row=5, column=0, pady=15)
    tk.Button(win, text="Delete Student", width=15, command=delete_student).grid(row=5, column=1)
    tk.Button(win, text="Clear", width=15, command=clear_fields).grid(row=6, column=0, columnspan=2)


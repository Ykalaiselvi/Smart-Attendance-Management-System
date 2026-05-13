import tkinter as tk
from tkinter import ttk
from database import get_connection


def report_window():
    win = tk.Toplevel()
    win.title("Attendance Report")
    win.geometry("650x420")
    win.configure(bg="#F0FFF0")   # Honeydew background

    # ===== Title =====
    title = tk.Label(
        win,
        text="Attendance Report",
        font=("Helvetica", 18, "bold"),
        bg="#6A5ACD",   # Slate blue
        fg="white",
        pady=10
    )
    title.pack(fill=tk.X, pady=10)

    # ===== Style for Treeview =====
    style = ttk.Style()
    style.theme_use("default")

    style.configure(
        "Treeview",
        background="#E6E6FA",   # Lavender
        foreground="black",
        rowheight=25,
        fieldbackground="#E6E6FA",
        font=("Arial", 11)
    )

    style.configure(
        "Treeview.Heading",
        background="#483D8B",   # Dark slate blue
        foreground="white",
        font=("Arial", 11, "bold")
    )

    style.map(
        "Treeview",
        background=[("selected", "#87CEFA")]  # Light blue when selected
    )

    # ===== Table =====
    columns = ("ID", "Student ID", "Date", "Status")
    tree = ttk.Treeview(win, columns=columns, show="headings")

    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, width=140, anchor="center")

    tree.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)

    # ===== Load data =====
    def load_data():
        for row in tree.get_children():
            tree.delete(row)

        con = get_connection()
        cur = con.cursor()

        cur.execute("SELECT * FROM attendance")
        rows = cur.fetchall()

        for row in rows:
            tree.insert("", tk.END, values=row)

        con.close()

    # ===== Load Button =====
    tk.Button(
        win,
        text="Load Report",
        font=("Arial", 12, "bold"),
        bg="#32CD32",   # Green
        fg="white",
        width=20,
        activebackground="#228B22",
        command=load_data
    ).pack(pady=10)

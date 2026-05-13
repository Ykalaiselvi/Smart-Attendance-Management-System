import tkinter as tk
from login import login_window
from student import student_window
from attendance import attendance_window
from report import report_window
from database import create_tables

create_tables()

def dashboard():
    root = tk.Tk()
    root.title("Scalable Software System")
    root.geometry("350x300")
    root.configure(bg="#FFF0F5")  # Light lavender background

    # Title label
    title = tk.Label(
        root,
        text="Dashboard",
        font=("Helvetica", 18, "bold"),
        bg="#8A2BE2",  # Blueviolet
        fg="white",
        pady=10
    )
    title.pack(fill=tk.X, pady=10)

    # Function to style buttons
    def create_button(text, command, color):
        btn = tk.Button(
            root,
            text=text,
            width=25,
            font=("Helvetica", 12, "bold"),
            bg=color,
            fg="white",
            activebackground="#555555",  # Dark gray when clicked
            activeforeground="white",
            relief="raised",
            bd=3,
            command=command
        )
        btn.pack(pady=5)
        return btn

    # Buttons
    create_button("Student Management", student_window, "#32CD32")   # Lime green
    create_button("Attendance Management", attendance_window, "#1E90FF")  # Dodger blue
    create_button("Attendance Report", report_window, "#FF8C00")      # Dark orange
    create_button("Exit", root.destroy, "#FF4500")                    # Red

    root.mainloop()

# Start project with login
login_window(dashboard)

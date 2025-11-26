import tkinter as tk
from tkinter import ttk, messagebox

students = []  # store data in memory

def calculate_grade(avg):
    if avg >= 80:
        return "A"
    elif avg >= 70:
        return "B"
    elif avg >= 60:
        return "C"
    elif avg >= 50:
        return "D"
    else:
        return "F"

def add_student():
    name = name_entry.get()
    try:
        m1 = float(mark1_entry.get())
        m2 = float(mark2_entry.get())
        m3 = float(mark3_entry.get())

        if name.strip() == "":
            messagebox.showerror("Error", "Enter student name.")
            return

        avg = round((m1 + m2 + m3) / 3, 2)
        grade = calculate_grade(avg)

        # Store student info
        students.append([name, m1, m2, m3, avg, grade])
        update_table()

        # Clear fields
        name_entry.delete(0, tk.END)
        mark1_entry.delete(0, tk.END)
        mark2_entry.delete(0, tk.END)
        mark3_entry.delete(0, tk.END)

    except ValueError:
        messagebox.showerror("Error", "Enter valid numbers for marks.")

def delete_student():
    selected = table.selection()

    if not selected:
        messagebox.showwarning("Warning", "Select a student to delete.")
        return

    index = int(selected[0])
    students.pop(index)
    update_table()

def update_table():
    for row in table.get_children():
        table.delete(row)

    for i, s in enumerate(students):
        table.insert("", "end", iid=i, values=s)

# ---------------- GUI ---------------- #

app = tk.Tk()
app.title("Student Grade Tracker")
app.geometry("650x500")
app.config(bg="white")

title = tk.Label(app, text="Student Grade Tracker", font=("Arial", 20, "bold"), bg="white")
title.pack(pady=10)

frame = tk.Frame(app, bg="white")
frame.pack(pady=10)

# Input fields
tk.Label(frame, text="Student Name:", bg="white", font=("Arial", 12)).grid(row=0, column=0)
name_entry = tk.Entry(frame, font=("Arial", 12), width=20)
name_entry.grid(row=0, column=1, padx=10)

tk.Label(frame, text="Mark 1:", bg="white", font=("Arial", 12)).grid(row=1, column=0)
mark1_entry = tk.Entry(frame, font=("Arial", 12), width=10)
mark1_entry.grid(row=1, column=1)

tk.Label(frame, text="Mark 2:", bg="white", font=("Arial", 12)).grid(row=2, column=0)
mark2_entry = tk.Entry(frame, font=("Arial", 12), width=10)
mark2_entry.grid(row=2, column=1)

tk.Label(frame, text="Mark 3:", bg="white", font=("Arial", 12)).grid(row=3, column=0)
mark3_entry = tk.Entry(frame, font=("Arial", 12), width=10)
mark3_entry.grid(row=3, column=1)

# Buttons
add_btn = tk.Button(app, text="Add Student", font=("Arial", 12), width=20, bg="#007bff", fg="white", command=add_student)
add_btn.pack(pady=5)

delete_btn = tk.Button(app, text="Delete Selected", font=("Arial", 12), width=20, bg="red", fg="white", command=delete_student)
delete_btn.pack(pady=5)

# Table
columns = ["Name", "Mark1", "Mark2", "Mark3", "Average", "Grade"]
table = ttk.Treeview(app, columns=columns, show="headings", height=10)

for col in columns:
    table.heading(col, text=col)
    table.column(col, width=100)

table.pack(pady=10)

app.mainloop()
import tkinter as tk
from tkinter import ttk, messagebox

# ---------------------- Sample Data (already added) ---------------------- #
students = [
    {"Roll": 101, "Name": "Aman Sharma", "Course": "BCA", "Marks": 85},
    {"Roll": 102, "Name": "Neha Singh", "Course": "MCA", "Marks": 90},
    {"Roll": 103, "Name": "Rohit Kumar", "Course": "BBA", "Marks": 78},
    {"Roll": 104, "Name": "Simran Kaur", "Course": "MBA", "Marks": 92},
    {"Roll": 105, "Name": "Raj Patel", "Course": "B.Tech", "Marks": 88},
]


# ---------------------- Functions ---------------------- #
def load_data():
    """Refresh treeview data"""
    tree.delete(*tree.get_children())
    for s in students:
        tree.insert("", "end", values=(s["Roll"], s["Name"], s["Course"], s["Marks"]))


def add_student():
    roll = roll_var.get().strip()
    name = name_var.get().strip()
    course = course_var.get().strip()
    marks = marks_var.get().strip()

    if not (roll and name and course and marks):
        messagebox.showwarning("Input Error", "All fields are required!")
        return

    try:
        roll_i = int(roll)
        marks_i = int(marks)
    except ValueError:
        messagebox.showerror("Input Error", "Roll and Marks must be numbers.")
        return

    # check duplicate
    for s in students:
        if s["Roll"] == roll_i:
            messagebox.showerror("Error", "Roll number already exists!")
            return

    students.append({"Roll": roll_i, "Name": name, "Course": course, "Marks": marks_i})
    messagebox.showinfo("Success", "Student added successfully!")
    clear_fields()
    load_data()


def delete_student():
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Select", "Select a student to delete!")
        return

    roll = tree.item(selected[0])["values"][0]

    if messagebox.askyesno("Confirm", f"Delete student with Roll No {roll}?"):
        for s in students:
            if s["Roll"] == roll:
                students.remove(s)
                messagebox.showinfo("Deleted", "Student deleted successfully!")
                load_data()
                break


def update_student():
    roll = roll_var.get().strip()
    name = name_var.get().strip()
    course = course_var.get().strip()
    marks = marks_var.get().strip()

    if not roll:
        messagebox.showwarning("Input Error", "Enter Roll No to update!")
        return

    try:
        roll_i = int(roll)
        marks_i = int(marks)
    except ValueError:
        messagebox.showerror("Input Error", "Roll and Marks must be numbers.")
        return

    for s in students:
        if s["Roll"] == roll_i:
            s["Name"] = name
            s["Course"] = course
            s["Marks"] = marks_i
            messagebox.showinfo("Updated", "Student record updated!")
            load_data()
            return

    messagebox.showwarning("Not Found", "No student found with that Roll No.")


def search_student():
    q = search_var.get().strip().lower()
    tree.delete(*tree.get_children())

    if q == "":
        load_data()
        return

    found = False
    for s in students:
        if (q in str(s["Roll"]).lower()) or (q in s["Name"].lower()) or (q in s["Course"].lower()):
            tree.insert("", "end", values=(s["Roll"], s["Name"], s["Course"], s["Marks"]))
            found = True
    if not found:
        messagebox.showinfo("No Results", "No student found matching your search.")


def on_tree_select(event):
    sel = tree.selection()
    if not sel:
        return
    row = tree.item(sel[0])["values"]
    roll_var.set(row[0])
    name_var.set(row[1])
    course_var.set(row[2])
    marks_var.set(row[3])


def clear_fields():
    roll_var.set("")
    name_var.set("")
    course_var.set("")
    marks_var.set("")
    search_var.set("")


# ---------------------- GUI ---------------------- #
root = tk.Tk()
root.title("🎓 Student Management System (No Database)")
root.geometry("900x550")
root.config(bg="#f2f2f2")

tk.Label(root, text="STUDENT MANAGEMENT SYSTEM", font=("Arial", 20, "bold"),
         bg="#1a73e8", fg="white").pack(fill="x")

frame = tk.Frame(root, bg="#f2f2f2")
frame.pack(pady=10, padx=10, fill="x")

roll_var = tk.StringVar()
name_var = tk.StringVar()
course_var = tk.StringVar()
marks_var = tk.StringVar()
search_var = tk.StringVar()

tk.Label(frame, text="Roll No:", bg="#f2f2f2").grid(row=0, column=0, padx=6, pady=6, sticky="w")
tk.Entry(frame, textvariable=roll_var, width=18).grid(row=0, column=1, padx=6, pady=6)

tk.Label(frame, text="Name:", bg="#f2f2f2").grid(row=0, column=2, padx=6, pady=6, sticky="w")
tk.Entry(frame, textvariable=name_var, width=30).grid(row=0, column=3, padx=6, pady=6)

tk.Label(frame, text="Course:", bg="#f2f2f2").grid(row=1, column=0, padx=6, pady=6, sticky="w")
tk.Entry(frame, textvariable=course_var, width=18).grid(row=1, column=1, padx=6, pady=6)

tk.Label(frame, text="Marks:", bg="#f2f2f2").grid(row=1, column=2, padx=6, pady=6, sticky="w")
tk.Entry(frame, textvariable=marks_var, width=10).grid(row=1, column=3, padx=6, pady=6, sticky="w")

# Search
tk.Label(frame, text="Search (Roll/Name/Course):", bg="#f2f2f2").grid(row=2, column=0, padx=6, pady=6, sticky="w")
tk.Entry(frame, textvariable=search_var, width=40).grid(row=2, column=1, columnspan=2, padx=6, pady=6, sticky="w")
tk.Button(frame, text="Search", bg="#1a73e8", fg="white", width=12, command=search_student).grid(row=2, column=3, padx=6, pady=6)
tk.Button(frame, text="Show All", bg="#34a853", fg="white", width=12, command=load_data).grid(row=2, column=4, padx=6, pady=6)

# Buttons
btn_frame = tk.Frame(root, bg="#f2f2f2")
btn_frame.pack(pady=8)

tk.Button(btn_frame, text="Add", bg="green", fg="white", width=12, command=add_student).grid(row=0, column=0, padx=6)
tk.Button(btn_frame, text="Update", bg="orange", fg="white", width=12, command=update_student).grid(row=0, column=1, padx=6)
tk.Button(btn_frame, text="Delete", bg="red", fg="white", width=12, command=delete_student).grid(row=0, column=2, padx=6)
tk.Button(btn_frame, text="Clear Fields", bg="gray", fg="white", width=12, command=clear_fields).grid(row=0, column=3, padx=6)

# Table
columns = ("roll", "name", "course", "marks")
tree = ttk.Treeview(root, columns=columns, show="headings", height=15)
for col in columns:
    tree.heading(col, text=col.title())
    tree.column(col, width=200 if col == "name" else 100, anchor="center")
tree.pack(fill="both", expand=True, padx=10, pady=10)

tree.bind("<<TreeviewSelect>>", on_tree_select)

# Load initial data
load_data()

root.mainloop()

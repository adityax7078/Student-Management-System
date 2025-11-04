import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector

# ---------------- Database Connection ----------------
def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="ADITya@1234",  # change this
        database="student_management"
    )

# ---------------- Main Application Class ----------------
class StudentManagementSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("🎓 Smart Student Management System")
        self.root.geometry("950x600")
        self.root.configure(bg="#0f172a")

        # ---------- Variables ----------
        self.name = tk.StringVar()
        self.roll_no = tk.StringVar()
        self.course = tk.StringVar()
        self.attendance = tk.StringVar()
        self.marks = tk.StringVar()

        # ---------- Title ----------
        title = tk.Label(self.root, text="Smart Student Management System",
                         font=("Helvetica", 22, "bold"), bg="#1e293b", fg="white")
        title.pack(fill="x")

        # ---------- Input Frame ----------
        frame = tk.Frame(self.root, bg="#1e293b")
        frame.place(x=20, y=60, width=400, height=500)

        lbl_title = tk.Label(frame, text="Student Details", font=("Arial", 16, "bold"), bg="#1e293b", fg="white")
        lbl_title.grid(row=0, column=0, columnspan=2, pady=10)

        labels = ["Name", "Roll No", "Course", "Attendance (%)", "Marks"]
        vars = [self.name, self.roll_no, self.course, self.attendance, self.marks]

        for i in range(len(labels)):
            tk.Label(frame, text=labels[i], font=("Arial", 12), bg="#1e293b", fg="white").grid(row=i+1, column=0, pady=8, padx=10, sticky="w")
            tk.Entry(frame, textvariable=vars[i], width=25).grid(row=i+1, column=1, pady=8, padx=10)

        # ---------- Buttons ----------
        tk.Button(frame, text="Add", command=self.add_student, width=10, bg="#10b981", fg="white").grid(row=7, column=0, pady=10)
        tk.Button(frame, text="Update", command=self.update_student, width=10, bg="#3b82f6", fg="white").grid(row=7, column=1, pady=10)
        tk.Button(frame, text="Delete", command=self.delete_student, width=10, bg="#ef4444", fg="white").grid(row=8, column=0, pady=10)
        tk.Button(frame, text="Clear", command=self.clear_fields, width=10, bg="#f59e0b", fg="white").grid(row=8, column=1, pady=10)

        # ---------- Table Frame ----------
        table_frame = tk.Frame(self.root, bg="#1e293b")
        table_frame.place(x=440, y=60, width=480, height=500)

        self.tree = ttk.Treeview(table_frame, columns=("ID", "Name", "Roll No", "Course", "Attendance", "Marks"), show="headings")
        for col in self.tree["columns"]:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=80)
        self.tree.pack(fill="both", expand=True)

        self.tree.bind("<ButtonRelease-1>", self.get_selected_row)

        # ---------- Load Data ----------
        self.load_data()

    # ---------------- CRUD Operations ----------------
    def add_student(self):
        if self.name.get() == "" or self.roll_no.get() == "":
            messagebox.showerror("Error", "All fields are required!")
            return

        con = connect_db()
        cur = con.cursor()
        cur.execute("INSERT INTO students (name, roll_no, course, attendance, marks) VALUES (%s, %s, %s, %s, %s)",
                    (self.name.get(), self.roll_no.get(), self.course.get(),
                     self.attendance.get(), self.marks.get()))
        con.commit()
        con.close()
        self.load_data()
        self.clear_fields()
        messagebox.showinfo("Success", "Student added successfully!")

    def load_data(self):
        con = connect_db()
        cur = con.cursor()
        cur.execute("SELECT * FROM students")
        rows = cur.fetchall()
        con.close()

        self.tree.delete(*self.tree.get_children())
        for row in rows:
            self.tree.insert("", "end", values=row)

    def get_selected_row(self, event):
        selected = self.tree.focus()
        data = self.tree.item(selected, "values")
        if data:
            self.clear_fields()
            self.name.set(data[1])
            self.roll_no.set(data[2])
            self.course.set(data[3])
            self.attendance.set(data[4])
            self.marks.set(data[5])
            self.selected_id = data[0]

    def update_student(self):
        try:
            con = connect_db()
            cur = con.cursor()
            cur.execute("UPDATE students SET name=%s, roll_no=%s, course=%s, attendance=%s, marks=%s WHERE id=%s",
                        (self.name.get(), self.roll_no.get(), self.course.get(),
                         self.attendance.get(), self.marks.get(), self.selected_id))
            con.commit()
            con.close()
            self.load_data()
            messagebox.showinfo("Updated", "Record updated successfully!")
        except:
            messagebox.showerror("Error", "Please select a record first!")

    def delete_student(self):
        try:
            con = connect_db()
            cur = con.cursor()
            cur.execute("DELETE FROM students WHERE id=%s", (self.selected_id,))
            con.commit()
            con.close()
            self.load_data()
            self.clear_fields()
            messagebox.showinfo("Deleted", "Record deleted successfully!")
        except:
            messagebox.showerror("Error", "Please select a record to delete!")

    def clear_fields(self):
        self.name.set("")
        self.roll_no.set("")
        self.course.set("")
        self.attendance.set("")
        self.marks.set("")

# ---------------- Run Application ----------------
if __name__ == "__main__":
    root = tk.Tk()
    app = StudentManagementSystem(root)
    root.mainloop()

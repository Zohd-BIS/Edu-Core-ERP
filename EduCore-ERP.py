import tkinter as tk
from tkinter import ttk, messagebox


# --- Data Classes ---
class Person:
    def __init__(self, name, nid, phone, program):
        self.name = name
        self.__nid = nid
        self.phone = phone
        self.faculty = "Commerce and Business Administration"
        self.program = program
        self.semester = "Second Semester"
        self.year = "2025"

    def get_details_dict(self):
        return {
            "Name": self.name,
            "Phone": self.phone,
            "Faculty": self.faculty,
            "Program": self.program,
            "Semester": self.semester,
            "Year": self.year
        }


class Doctor(Person):
    def __init__(self, name, nid, phone, program, doc_code, course, salary):
        super().__init__(name, nid, phone, program)
        self.doc_code = doc_code
        self.course = course
        self.salary = salary
        self.hours_worked = 0

    def calculate_salary(self):
        if self.hours_worked > 30:
            overtime = self.hours_worked - 30
            overtime_amount = overtime * (self.salary / 30)
            return self.salary + overtime_amount
        return self.salary


class Student(Person):
    def __init__(self, name, nid, phone, program, student_id, email):
        super().__init__(name, nid, phone, program)
        self.student_id = student_id
        self.email = email

    def get_nid(self):
        return self._Person__nid

    def set_nid(self, new_nid):
        self._Person__nid = new_nid


# --- GUI Application ---
class UniversityGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("University Management System (BIS)")
        self.root.geometry("650x600")

        # Objects to hold current created accounts
        self.current_doctor = None
        self.current_student = None

        # Style Configuration
        self.style = ttk.Style()
        self.style.configure("TLabel", font=("Arial", 11))
        self.style.configure("TButton", font=("Arial", 10, "bold"), padding=5)

        # Notebook for Tabs
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=10)

        # Create Tabs
        self.doctor_tab = ttk.Frame(self.notebook)
        self.student_tab = ttk.Frame(self.notebook)

        self.notebook.add(self.doctor_tab, text=" Doctor System ")
        self.notebook.add(self.student_tab, text=" Student System ")

        self.setup_doctor_ui()
        self.setup_student_ui()

    # --- Doctor UI Setup ---
    def setup_doctor_ui(self):
        # Create Frame
        create_frame = ttk.LabelFrame(self.doctor_tab, text=" Create Doctor Account ")
        create_frame.pack(fill="x", padx=15, pady=10)

        fields = ["Name:", "NID:", "Phone:", "Program:", "Doctor Code:", "Course:", "Base Salary:"]
        self.doc_entries = {}

        for i, field in enumerate(fields):
            lbl = ttk.Label(create_frame, text=field)
            lbl.grid(row=i, column=0, padx=10, pady=5, sticky="w")
            ent = ttk.Entry(create_frame, width=35)
            ent.grid(row=i, column=1, padx=10, pady=5)
            self.doc_entries[field] = ent

        btn_create = ttk.Button(create_frame, text="Save Doctor Account", command=self.create_doctor)
        btn_create.grid(row=len(fields), column=0, columnspan=2, pady=10)

        # Operations Frame
        ops_frame = ttk.LabelFrame(self.doctor_tab, text=" Doctor Operations & Salary ")
        ops_frame.pack(fill="both", expand=True, padx=15, pady=10)

        ttk.Label(ops_frame, text="Add Worked Hours:").grid(row=0, column=0, padx=10, pady=10, sticky="w")
        self.hours_entry = ttk.Entry(ops_frame, width=15)
        self.hours_entry.grid(row=0, column=1, padx=10, pady=10, sticky="w")

        btn_add_hours = ttk.Button(ops_frame, text="Add Hours", command=self.add_doctor_hours)
        btn_add_hours.grid(row=0, column=2, padx=10, pady=10)

        btn_details = ttk.Button(ops_frame, text="Show Profile Details", command=self.show_doctor_details)
        btn_details.grid(row=1, column=0, padx=10, pady=10)

        btn_salary = ttk.Button(ops_frame, text="Check Current Salary", command=self.check_doctor_salary)
        btn_salary.grid(row=1, column=1, padx=10, pady=10)

    # --- Student UI Setup ---
    def setup_student_ui(self):
        create_frame = ttk.LabelFrame(self.student_tab, text=" Create Student Account ")
        create_frame.pack(fill="x", padx=15, pady=10)

        fields = ["Name:", "NID:", "Phone:", "Program:", "Student ID:", "Email:"]
        self.std_entries = {}

        for i, field in enumerate(fields):
            lbl = ttk.Label(create_frame, text=field)
            lbl.grid(row=i, column=0, padx=10, pady=5, sticky="w")
            ent = ttk.Entry(create_frame, width=35)
            ent.grid(row=i, column=1, padx=10, pady=5)
            self.std_entries[field] = ent

        btn_create = ttk.Button(create_frame, text="Save Student Account", command=self.create_student)
        btn_create.grid(row=len(fields), column=0, columnspan=2, pady=10)

        # Operations Frame
        ops_frame = ttk.LabelFrame(self.student_tab, text=" Student Operations ")
        ops_frame.pack(fill="both", expand=True, padx=15, pady=10)

        btn_details = ttk.Button(ops_frame, text="Show Student Details", command=self.show_student_details)
        btn_details.grid(row=0, column=0, padx=10, pady=10)

        btn_nid = ttk.Button(ops_frame, text="View Secure NID", command=self.view_student_nid)
        btn_nid.grid(row=0, column=1, padx=10, pady=10)

        ttk.Label(ops_frame, text="Update NID:").grid(row=1, column=0, padx=10, pady=10, sticky="w")
        self.new_nid_entry = ttk.Entry(ops_frame, width=20)
        self.new_nid_entry.grid(row=1, column=1, padx=10, pady=10, sticky="w")

        btn_update_nid = ttk.Button(ops_frame, text="Update NID", command=self.update_student_nid)
        btn_update_nid.grid(row=1, column=2, padx=10, pady=10)

    # --- Logic Functions ---
    def create_doctor(self):
        try:
            name = self.doc_entries["Name:"].get()
            nid = self.doc_entries["NID:"].get()
            phone = self.doc_entries["Phone:"].get()
            prog = self.doc_entries["Program:"].get()
            code = self.doc_entries["Doctor Code:"].get()
            course = self.doc_entries["Course:"].get()
            salary = float(self.doc_entries["Base Salary:"].get())

            if not name or not nid:
                raise ValueError("Name and NID are required!")

            self.current_doctor = Doctor(name, nid, phone, prog, code, course, salary)
            messagebox.showinfo("Success", "Doctor Account Created Successfully!")
        except ValueError as e:
            messagebox.showerror("Error", f"Invalid Input: {str(e)}")

    def add_doctor_hours(self):
        if not self.current_doctor:
            messagebox.showwarning("Warning", "Please create a doctor account first!")
            return
        try:
            hours = int(self.hours_entry.get())
            self.current_doctor.hours_worked += hours
            messagebox.showinfo("Success", f"Added {hours} hours. Total hours now: {self.current_doctor.hours_worked}")
            self.hours_entry.delete(0, tk.END)
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number of hours!")

    def show_doctor_details(self):
        if not self.current_doctor:
            messagebox.showwarning("Warning", "No Doctor Account Found!")
            return
        details = self.current_doctor.get_details_dict()
        details_str = "\n".join([f"{k}: {v}" for k, v in details.items()])
        details_str += f"\nCode: {self.current_doctor.doc_code}\nCourse: {self.current_doctor.course}"
        messagebox.showinfo("Doctor Profile", details_str)

    def check_doctor_salary(self):
        if not self.current_doctor:
            messagebox.showwarning("Warning", "No Doctor Account Found!")
            return
        total_sal = self.current_doctor.calculate_salary()
        messagebox.showinfo("Salary Check",
                            f"Base Salary: {self.current_doctor.salary}\nTotal Hours Worked: {self.current_doctor.hours_worked}\nFinal Salary (with Overtime if >30h): {total_sal}")

    def create_student(self):
        try:
            name = self.std_entries["Name:"].get()
            nid = self.std_entries["NID:"].get()
            phone = self.std_entries["Phone:"].get()
            prog = self.std_entries["Program:"].get()
            sid = self.std_entries["Student ID:"].get()
            email = self.std_entries["Email:"].get()

            if not name or not nid:
                raise ValueError("Name and NID are required!")

            self.current_student = Student(name, nid, phone, prog, sid, email)
            messagebox.showinfo("Success", "Student Account Created Successfully!")
        except ValueError as e:
            messagebox.showerror("Error", f"Invalid Input: {str(e)}")

    def show_student_details(self):
        if not self.current_student:
            messagebox.showwarning("Warning", "No Student Account Found!")
            return
        details = self.current_student.get_details_dict()
        details_str = "\n".join([f"{k}: {v}" for k, v in details.items()])
        details_str += f"\nStudent ID: {self.current_student.student_id}\nEmail: {self.current_student.email}"
        messagebox.showinfo("Student Profile", details_str)

    def view_student_nid(self):
        if not self.current_student:
            messagebox.showwarning("Warning", "No Student Account Found!")
            return
        messagebox.showinfo("Secure NID Lookup", f"Student Private NID: {self.current_student.get_nid()}")

    def update_student_nid(self):
        if not self.current_student:
            messagebox.showwarning("Warning", "No Student Account Found!")
            return
        new_nid = self.new_nid_entry.get()
        if new_nid:
            self.current_student.set_nid(new_nid)
            messagebox.showinfo("Success", "NID Updated Successfully via Setter!")
            self.new_nid_entry.delete(0, tk.END)
        else:
            messagebox.showerror("Error", "Please enter a valid NID!")


if __name__ == "__main__":
    root = tk.Tk()
    app = UniversityGUI(root)
    root.mainloop()
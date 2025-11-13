import tkinter as tk
from tkinter import ttk, messagebox

class EmployeeWindow(tk.Toplevel):
    def __init__(self, parent, db_connection):
        super().__init__(parent)
        self.db = db_connection
        self.title("Manage Employees")
        self.geometry("1000x600")

        # --- Main Frames ---
        form_frame = ttk.LabelFrame(self, text="Employee Details", padding=10)
        form_frame.pack(fill=tk.X, padx=10, pady=5)

        tree_frame = ttk.LabelFrame(self, text="Employee List", padding=10)
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

        # --- Form Inputs ---
        self.entries = {}
        fields = ["Name", "Position", "Salary", "Store ID"]
        for i, field in enumerate(fields):
            label = ttk.Label(form_frame, text=f"{field}:")
            label.grid(row=i, column=0, padx=5, pady=5, sticky=tk.W)
            entry = ttk.Entry(form_frame, width=40)
            entry.grid(row=i, column=1, padx=5, pady=5, sticky=tk.EW)
            self.entries[field] = entry
        
        form_frame.columnconfigure(1, weight=1)

        # --- Action Buttons ---
        button_frame = ttk.Frame(form_frame)
        button_frame.grid(row=len(fields), column=0, columnspan=2, pady=10)

        add_btn = ttk.Button(button_frame, text="Add Employee", command=self.add_employee)
        add_btn.pack(side=tk.LEFT, padx=5)
        
        update_btn = ttk.Button(button_frame, text="Update Selected", command=self.update_employee)
        update_btn.pack(side=tk.LEFT, padx=5)

        delete_btn = ttk.Button(button_frame, text="Delete Selected", command=self.delete_employee)
        delete_btn.pack(side=tk.LEFT, padx=5)

        clear_btn = ttk.Button(button_frame, text="Clear Fields", command=self.clear_fields)
        clear_btn.pack(side=tk.LEFT, padx=5)

        # --- TreeView for Employee List ---
        columns = ("employee_id", "name", "position", "salary", "store_id")
        self.tree = ttk.Treeview(tree_frame, columns=columns, show="headings")
        
        # Define headings
        self.tree.heading("employee_id", text="ID")
        self.tree.heading("name", text="Name")
        self.tree.heading("position", text="Position")
        self.tree.heading("salary", text="Salary")
        self.tree.heading("store_id", text="Store ID")

        # Set column widths
        self.tree.column("employee_id", width=50, anchor=tk.CENTER)
        self.tree.column("name", width=200)
        self.tree.column("position", width=150)
        self.tree.column("salary", width=100, anchor=tk.E)
        self.tree.column("store_id", width=80, anchor=tk.CENTER)

        self.tree.pack(fill=tk.BOTH, expand=True)
        self.tree.bind("<<TreeviewSelect>>", self.on_employee_select)

        self.load_employees()

    def load_employees(self):
        # Clear the existing tree view
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        try:
            cursor = self.db.cursor()
            cursor.execute("SELECT employee_id, name, position, salary, store_id FROM employee")
            rows = cursor.fetchall()
            for row in rows:
                self.tree.insert("", tk.END, values=row)
            cursor.close()
        except Exception as e:
            messagebox.showerror("Database Error", f"Failed to load employees: {e}")

    def add_employee(self):
        # Retrieve data from entries
        name = self.entries["Name"].get()
        position = self.entries["Position"].get()
        salary = self.entries["Salary"].get()
        store_id = self.entries["Store ID"].get()

        # Basic validation
        if not all([name, position, salary, store_id]):
            messagebox.showerror("Input Error", "All fields are required.")
            return

        try:
            cursor = self.db.cursor()
            query = "INSERT INTO employee (name, position, salary, store_id) VALUES (%s, %s, %s, %s)"
            cursor.execute(query, (name, position, salary, store_id))
            self.db.commit()
            cursor.close()
            messagebox.showinfo("Success", "Employee added successfully.")
            self.load_employees() # Refresh the list
            self.clear_fields()
        except Exception as e:
            self.db.rollback()
            messagebox.showerror("Database Error", f"Failed to add employee: {e}")

    def update_employee(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showerror("Selection Error", "Please select an employee to update.")
            return

        # Retrieve data from entries
        name = self.entries["Name"].get()
        position = self.entries["Position"].get()
        salary = self.entries["Salary"].get()
        store_id = self.entries["Store ID"].get()

        if not all([name, position, salary, store_id]):
            messagebox.showerror("Input Error", "All fields are required.")
            return
            
        employee_id = self.tree.item(selected_item, "values")[0]

        try:
            cursor = self.db.cursor()
            query = "UPDATE employee SET name=%s, position=%s, salary=%s, store_id=%s WHERE employee_id=%s"
            cursor.execute(query, (name, position, salary, store_id, employee_id))
            self.db.commit()
            cursor.close()
            messagebox.showinfo("Success", "Employee updated successfully.")
            self.load_employees() # Refresh the list
            self.clear_fields()
        except Exception as e:
            self.db.rollback()
            messagebox.showerror("Database Error", f"Failed to update employee: {e}")

    def delete_employee(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showerror("Selection Error", "Please select an employee to delete.")
            return

        if not messagebox.askyesno("Confirm Delete", "Are you sure you want to delete the selected employee?"):
            return

        employee_id = self.tree.item(selected_item, "values")[0]

        try:
            cursor = self.db.cursor()
            query = "DELETE FROM employee WHERE employee_id = %s"
            cursor.execute(query, (employee_id,))
            self.db.commit()
            cursor.close()
            messagebox.showinfo("Success", "Employee deleted successfully.")
            self.load_employees() # Refresh the list
            self.clear_fields()
        except Exception as e:
            self.db.rollback()
            messagebox.showerror("Database Error", f"Failed to delete employee: {e}")

    def on_employee_select(self, event):
        selected_item = self.tree.selection()
        if not selected_item:
            return

        # Get data from the selected row
        item = self.tree.item(selected_item)
        values = item['values']
        
        # Clear existing entry fields
        self.clear_fields()

        # Populate entry fields
        self.entries["Name"].insert(0, values[1])
        self.entries["Position"].insert(0, values[2])
        self.entries["Salary"].insert(0, values[3])
        self.entries["Store ID"].insert(0, values[4])

    def clear_fields(self):
        for entry in self.entries.values():
            entry.delete(0, tk.END)

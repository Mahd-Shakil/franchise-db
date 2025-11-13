import tkinter as tk
from tkinter import ttk, messagebox
from db_connector import connect_db
from employee_window import EmployeeWindow
from query_window import QueryWindow
from store_window import StoreWindow
from product_window import ProductWindow
from franchise_agreement_window import FranchiseAgreementWindow

class App(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Franchise DB GUI")
        self.geometry("800x600")

        # Main container frame
        main_frame = ttk.Frame(self, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)

        # --- CRUD Operations Section ---
        crud_frame = ttk.LabelFrame(main_frame, text="CRUD Operations", padding="10")
        crud_frame.pack(fill=tk.X, pady=5)

        # Buttons for each table
        employee_btn = ttk.Button(crud_frame, text="Manage Employees", command=self.open_employee_window)
        employee_btn.pack(side=tk.LEFT, padx=5)

        store_btn = ttk.Button(crud_frame, text="Manage Stores", command=self.open_store_window)
        store_btn.pack(side=tk.LEFT, padx=5)

        product_btn = ttk.Button(crud_frame, text="Manage Products", command=self.open_product_window)
        product_btn.pack(side=tk.LEFT, padx=5)

        franchise_agreement_btn = ttk.Button(crud_frame, text="Manage Franchise Agreements", command=self.open_franchise_agreement_window)
        franchise_agreement_btn.pack(side=tk.LEFT, padx=5)


        # --- Advanced Queries Section ---
        query_frame = ttk.LabelFrame(main_frame, text="Advanced Queries & Reports", padding="10")
        query_frame.pack(fill=tk.BOTH, expand=True, pady=5)

        run_query_btn = ttk.Button(query_frame, text="Run Advanced Queries", command=self.open_query_window)
        run_query_btn.pack(pady=5)


        # --- Status Bar ---
        self.status_var = tk.StringVar()
        status_bar = ttk.Label(self, textvariable=self.status_var, relief=tk.SUNKEN, anchor=tk.W)
        status_bar.pack(side=tk.BOTTOM, fill=tk.X)

        self.db_connection = None
        self.connect_to_database()

    def open_employee_window(self):
        if self.db_connection and self.db_connection.is_connected():
            EmployeeWindow(self, self.db_connection)
        else:
            messagebox.showerror("Database Error", "Database connection is not available.")

    def open_store_window(self):
        if self.db_connection and self.db_connection.is_connected():
            StoreWindow(self, self.db_connection)
        else:
            messagebox.showerror("Database Error", "Database connection is not available.")

    def open_query_window(self):
        if self.db_connection and self.db_connection.is_connected():
            QueryWindow(self, self.db_connection)
        else:
            messagebox.showerror("Database Error", "Database connection is not available.")

    def open_product_window(self):
        if self.db_connection and self.db_connection.is_connected():
            ProductWindow(self, self.db_connection)
        else:
            messagebox.showerror("Database Error", "Database connection is not available.")

    def open_franchise_agreement_window(self):
        if self.db_connection and self.db_connection.is_connected():
            FranchiseAgreementWindow(self, self.db_connection)
        else:
            messagebox.showerror("Database Error", "Database connection is not available.")

    def connect_to_database(self):
        self.status_var.set("Connecting to database...")
        self.db_connection = connect_db()
        if self.db_connection and self.db_connection.is_connected():
            self.status_var.set("Database connection successful.")
        else:
            self.status_var.set("Database connection failed. Check credentials in db_connector.py")

def main():
    app = App()
    app.mainloop()

if __name__ == "__main__":
    main()

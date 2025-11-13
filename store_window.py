import tkinter as tk
from tkinter import ttk, messagebox

class StoreWindow(tk.Toplevel):
    def __init__(self, parent, db_connection):
        super().__init__(parent)
        self.db = db_connection
        self.title("Manage Stores")
        self.geometry("1200x600")

        # --- Main Frames ---
        form_frame = ttk.LabelFrame(self, text="Store Details", padding=10)
        form_frame.pack(fill=tk.X, padx=10, pady=5)

        tree_frame = ttk.LabelFrame(self, text="Store List", padding=10)
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

        # --- Form Inputs ---
        self.entries = {}
        fields = ["Address", "City", "Province", "Postal Code", "Phone", "Email", "Franchisee ID"]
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

        add_btn = ttk.Button(button_frame, text="Add Store", command=self.add_store)
        add_btn.pack(side=tk.LEFT, padx=5)
        
        update_btn = ttk.Button(button_frame, text="Update Selected", command=self.update_store)
        update_btn.pack(side=tk.LEFT, padx=5)

        delete_btn = ttk.Button(button_frame, text="Delete Selected", command=self.delete_store)
        delete_btn.pack(side=tk.LEFT, padx=5)

        clear_btn = ttk.Button(button_frame, text="Clear Fields", command=self.clear_fields)
        clear_btn.pack(side=tk.LEFT, padx=5)

        # --- TreeView for Store List ---
        columns = ("store_id", "address", "city", "province", "postal_code", "phone", "email", "franchisee_id")
        self.tree = ttk.Treeview(tree_frame, columns=columns, show="headings")
        
        # Define headings
        self.tree.heading("store_id", text="ID")
        self.tree.heading("address", text="Address")
        self.tree.heading("city", text="City")
        self.tree.heading("province", text="Province")
        self.tree.heading("postal_code", text="Postal Code")
        self.tree.heading("phone", text="Phone")
        self.tree.heading("email", text="Email")
        self.tree.heading("franchisee_id", text="Franchisee ID")

        # Set column widths
        self.tree.column("store_id", width=50, anchor=tk.CENTER)
        self.tree.column("address", width=200)
        self.tree.column("city", width=100)
        self.tree.column("province", width=100)
        self.tree.column("postal_code", width=100)
        self.tree.column("phone", width=120)
        self.tree.column("email", width=150)
        self.tree.column("franchisee_id", width=100, anchor=tk.CENTER)

        self.tree.pack(fill=tk.BOTH, expand=True)
        self.tree.bind("<<TreeviewSelect>>", self.on_store_select)

        self.load_stores()

    def load_stores(self):
        # Clear the existing tree view
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        try:
            cursor = self.db.cursor()
            cursor.execute("SELECT store_id, address, city, province, postal_code, phone, email, franchisee_id FROM store")
            rows = cursor.fetchall()
            for row in rows:
                self.tree.insert("", tk.END, values=row)
            cursor.close()
        except Exception as e:
            messagebox.showerror("Database Error", f"Failed to load stores: {e}")

    def add_store(self):
        # Retrieve data from entries
        address = self.entries["Address"].get()
        city = self.entries["City"].get()
        province = self.entries["Province"].get()
        postal_code = self.entries["Postal Code"].get()
        phone = self.entries["Phone"].get()
        email = self.entries["Email"].get()
        franchisee_id = self.entries["Franchisee ID"].get()

        # Basic validation
        if not all([address, city, province, postal_code, phone, email, franchisee_id]):
            messagebox.showerror("Input Error", "All fields are required.")
            return

        try:
            cursor = self.db.cursor()
            query = "INSERT INTO store (address, city, province, postal_code, phone, email, franchisee_id) VALUES (%s, %s, %s, %s, %s, %s, %s)"
            cursor.execute(query, (address, city, province, postal_code, phone, email, franchisee_id))
            self.db.commit()
            cursor.close()
            messagebox.showinfo("Success", "Store added successfully.")
            self.load_stores() # Refresh the list
            self.clear_fields()
        except Exception as e:
            self.db.rollback()
            messagebox.showerror("Database Error", f"Failed to add store: {e}")

    def update_store(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showerror("Selection Error", "Please select a store to update.")
            return

        # Retrieve data from entries
        address = self.entries["Address"].get()
        city = self.entries["City"].get()
        province = self.entries["Province"].get()
        postal_code = self.entries["Postal Code"].get()
        phone = self.entries["Phone"].get()
        email = self.entries["Email"].get()
        franchisee_id = self.entries["Franchisee ID"].get()

        if not all([address, city, province, postal_code, phone, email, franchisee_id]):
            messagebox.showerror("Input Error", "All fields are required.")
            return
            
        store_id = self.tree.item(selected_item, "values")[0]

        try:
            cursor = self.db.cursor()
            query = "UPDATE store SET address=%s, city=%s, province=%s, postal_code=%s, phone=%s, email=%s, franchisee_id=%s WHERE store_id=%s"
            cursor.execute(query, (address, city, province, postal_code, phone, email, franchisee_id, store_id))
            self.db.commit()
            cursor.close()
            messagebox.showinfo("Success", "Store updated successfully.")
            self.load_stores() # Refresh the list
            self.clear_fields()
        except Exception as e:
            self.db.rollback()
            messagebox.showerror("Database Error", f"Failed to update store: {e}")

    def delete_store(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showerror("Selection Error", "Please select a store to delete.")
            return

        if not messagebox.askyesno("Confirm Delete", "Are you sure you want to delete the selected store?"):
            return

        store_id = self.tree.item(selected_item, "values")[0]

        try:
            cursor = self.db.cursor()
            query = "DELETE FROM store WHERE store_id = %s"
            cursor.execute(query, (store_id,))
            self.db.commit()
            cursor.close()
            messagebox.showinfo("Success", "Store deleted successfully.")
            self.load_stores() # Refresh the list
            self.clear_fields()
        except Exception as e:
            self.db.rollback()
            messagebox.showerror("Database Error", f"Failed to delete store: {e}")

    def on_store_select(self, event):
        selected_item = self.tree.selection()
        if not selected_item:
            return

        # Get data from the selected row
        item = self.tree.item(selected_item)
        values = item['values']
        
        # Clear existing entry fields
        self.clear_fields()

        # Populate entry fields
        self.entries["Address"].insert(0, values[1])
        self.entries["City"].insert(0, values[2])
        self.entries["Province"].insert(0, values[3])
        self.entries["Postal Code"].insert(0, values[4])
        self.entries["Phone"].insert(0, values[5])
        self.entries["Email"].insert(0, values[6])
        self.entries["Franchisee ID"].insert(0, values[7])

    def clear_fields(self):
        for entry in self.entries.values():
            entry.delete(0, tk.END)

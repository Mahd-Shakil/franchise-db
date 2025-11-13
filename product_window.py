import tkinter as tk
from tkinter import ttk, messagebox

class ProductWindow(tk.Toplevel):
    def __init__(self, parent, db_connection):
        super().__init__(parent)
        self.db = db_connection
        self.title("Manage Products")
        self.geometry("800x500")

        # --- Main Frames ---
        form_frame = ttk.LabelFrame(self, text="Product Details", padding=10)
        form_frame.pack(fill=tk.X, padx=10, pady=5)

        tree_frame = ttk.LabelFrame(self, text="Product List", padding=10)
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

        # --- Form Inputs ---
        self.entries = {}
        fields = ["Name", "Price"]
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

        add_btn = ttk.Button(button_frame, text="Add Product", command=self.add_product)
        add_btn.pack(side=tk.LEFT, padx=5)
        
        update_btn = ttk.Button(button_frame, text="Update Selected", command=self.update_product)
        update_btn.pack(side=tk.LEFT, padx=5)

        delete_btn = ttk.Button(button_frame, text="Delete Selected", command=self.delete_product)
        delete_btn.pack(side=tk.LEFT, padx=5)

        clear_btn = ttk.Button(button_frame, text="Clear Fields", command=self.clear_fields)
        clear_btn.pack(side=tk.LEFT, padx=5)

        # --- TreeView for Product List ---
        columns = ("product_id", "name", "price")
        self.tree = ttk.Treeview(tree_frame, columns=columns, show="headings")
        
        # Define headings
        self.tree.heading("product_id", text="ID")
        self.tree.heading("name", text="Name")
        self.tree.heading("price", text="Price")

        # Set column widths
        self.tree.column("product_id", width=50, anchor=tk.CENTER)
        self.tree.column("name", width=200)
        self.tree.column("price", width=100, anchor=tk.E)

        self.tree.pack(fill=tk.BOTH, expand=True)
        self.tree.bind("<<TreeviewSelect>>", self.on_product_select)

        self.load_products()

    def load_products(self):
        # Clear the existing tree view
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        try:
            cursor = self.db.cursor()
            cursor.execute("SELECT product_id, name, price FROM product")
            rows = cursor.fetchall()
            for row in rows:
                self.tree.insert("", tk.END, values=row)
            cursor.close()
        except Exception as e:
            messagebox.showerror("Database Error", f"Failed to load products: {e}")

    def add_product(self):
        # Retrieve data from entries
        name = self.entries["Name"].get()
        price = self.entries["Price"].get()

        # Basic validation
        if not all([name, price]):
            messagebox.showerror("Input Error", "All fields are required.")
            return

        try:
            cursor = self.db.cursor()
            query = "INSERT INTO product (name, price) VALUES (%s, %s)"
            cursor.execute(query, (name, price))
            self.db.commit()
            cursor.close()
            messagebox.showinfo("Success", "Product added successfully.")
            self.load_products() # Refresh the list
            self.clear_fields()
        except Exception as e:
            self.db.rollback()
            messagebox.showerror("Database Error", f"Failed to add product: {e}")

    def update_product(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showerror("Selection Error", "Please select a product to update.")
            return

        # Retrieve data from entries
        name = self.entries["Name"].get()
        price = self.entries["Price"].get()

        if not all([name, price]):
            messagebox.showerror("Input Error", "All fields are required.")
            return
            
        product_id = self.tree.item(selected_item, "values")[0]

        try:
            cursor = self.db.cursor()
            query = "UPDATE product SET name=%s, price=%s WHERE product_id=%s"
            cursor.execute(query, (name, price, product_id))
            self.db.commit()
            cursor.close()
            messagebox.showinfo("Success", "Product updated successfully.")
            self.load_products() # Refresh the list
            self.clear_fields()
        except Exception as e:
            self.db.rollback()
            messagebox.showerror("Database Error", f"Failed to update product: {e}")

    def delete_product(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showerror("Selection Error", "Please select a product to delete.")
            return

        if not messagebox.askyesno("Confirm Delete", "Are you sure you want to delete the selected product?"):
            return

        product_id = self.tree.item(selected_item, "values")[0]

        try:
            cursor = self.db.cursor()
            query = "DELETE FROM product WHERE product_id = %s"
            cursor.execute(query, (product_id,))
            self.db.commit()
            cursor.close()
            messagebox.showinfo("Success", "Product deleted successfully.")
            self.load_products() # Refresh the list
            self.clear_fields()
        except Exception as e:
            self.db.rollback()
            messagebox.showerror("Database Error", f"Failed to delete product: {e}")

    def on_product_select(self, event):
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
        self.entries["Price"].insert(0, values[2])

    def clear_fields(self):
        for entry in self.entries.values():
            entry.delete(0, tk.END)
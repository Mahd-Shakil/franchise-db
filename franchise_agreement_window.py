import tkinter as tk
from tkinter import ttk, messagebox

class FranchiseAgreementWindow(tk.Toplevel):
    def __init__(self, parent, db_connection):
        super().__init__(parent)
        self.db = db_connection
        self.title("Manage Franchise Agreements")
        self.geometry("1000x600")

        # --- Main Frames ---
        form_frame = ttk.LabelFrame(self, text="Franchise Agreement Details", padding=10)
        form_frame.pack(fill=tk.X, padx=10, pady=5)

        tree_frame = ttk.LabelFrame(self, text="Franchise Agreement List", padding=10)
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

        # --- Form Inputs ---
        self.entries = {}
        fields = ["Start Date (YYYY-MM-DD)", "End Date (YYYY-MM-DD)", "Royalty Rate (%)", "Franchisor ID", "Franchisee ID"]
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

        add_btn = ttk.Button(button_frame, text="Add Agreement", command=self.add_agreement)
        add_btn.pack(side=tk.LEFT, padx=5)
        
        update_btn = ttk.Button(button_frame, text="Update Selected", command=self.update_agreement)
        update_btn.pack(side=tk.LEFT, padx=5)

        delete_btn = ttk.Button(button_frame, text="Delete Selected", command=self.delete_agreement)
        delete_btn.pack(side=tk.LEFT, padx=5)

        clear_btn = ttk.Button(button_frame, text="Clear Fields", command=self.clear_fields)
        clear_btn.pack(side=tk.LEFT, padx=5)

        # --- TreeView for Agreement List ---
        columns = ("agreement_id", "start_date", "end_date", "royalty_rate", "franchisor_id", "franchisee_id")
        self.tree = ttk.Treeview(tree_frame, columns=columns, show="headings")
        
        # Define headings
        self.tree.heading("agreement_id", text="ID")
        self.tree.heading("start_date", text="Start Date")
        self.tree.heading("end_date", text="End Date")
        self.tree.heading("royalty_rate", text="Royalty Rate (%)")
        self.tree.heading("franchisor_id", text="Franchisor ID")
        self.tree.heading("franchisee_id", text="Franchisee ID")

        # Set column widths
        self.tree.column("agreement_id", width=50, anchor=tk.CENTER)
        self.tree.column("start_date", width=120)
        self.tree.column("end_date", width=120)
        self.tree.column("royalty_rate", width=100, anchor=tk.E)
        self.tree.column("franchisor_id", width=100, anchor=tk.CENTER)
        self.tree.column("franchisee_id", width=100, anchor=tk.CENTER)

        self.tree.pack(fill=tk.BOTH, expand=True)
        self.tree.bind("<<TreeviewSelect>>", self.on_agreement_select)

        self.load_agreements()

    def load_agreements(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        try:
            cursor = self.db.cursor()
            cursor.execute("SELECT agreement_id, start_date, end_date, royalty_rate, franchisor_id, franchisee_id FROM franchise_agreement")
            rows = cursor.fetchall()
            for row in rows:
                # Format dates for display
                start_date = row[1].strftime('%Y-%m-%d') if row[1] else ''
                end_date = row[2].strftime('%Y-%m-%d') if row[2] else ''
                self.tree.insert("", tk.END, values=(row[0], start_date, end_date, row[3], row[4], row[5]))
            cursor.close()
        except Exception as e:
            messagebox.showerror("Database Error", f"Failed to load agreements: {e}")

    def add_agreement(self):
        start_date = self.entries["Start Date (YYYY-MM-DD)"].get()
        end_date = self.entries["End Date (YYYY-MM-DD)"].get() or None
        royalty_rate = self.entries["Royalty Rate (%)"].get()
        franchisor_id = self.entries["Franchisor ID"].get()
        franchisee_id = self.entries["Franchisee ID"].get()

        if not all([start_date, royalty_rate, franchisor_id, franchisee_id]):
            messagebox.showerror("Input Error", "Start Date, Royalty Rate, Franchisor ID, and Franchisee ID are required.")
            return

        try:
            cursor = self.db.cursor()
            query = "INSERT INTO franchise_agreement (start_date, end_date, royalty_rate, franchisor_id, franchisee_id) VALUES (%s, %s, %s, %s, %s)"
            cursor.execute(query, (start_date, end_date, royalty_rate, franchisor_id, franchisee_id))
            self.db.commit()
            cursor.close()
            messagebox.showinfo("Success", "Agreement added successfully.")
            self.load_agreements()
            self.clear_fields()
        except Exception as e:
            self.db.rollback()
            messagebox.showerror("Database Error", f"Failed to add agreement: {e}")

    def update_agreement(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showerror("Selection Error", "Please select an agreement to update.")
            return

        start_date = self.entries["Start Date (YYYY-MM-DD)"].get()
        end_date = self.entries["End Date (YYYY-MM-DD)"].get() or None
        royalty_rate = self.entries["Royalty Rate (%)"].get()
        franchisor_id = self.entries["Franchisor ID"].get()
        franchisee_id = self.entries["Franchisee ID"].get()

        if not all([start_date, royalty_rate, franchisor_id, franchisee_id]):
            messagebox.showerror("Input Error", "Start Date, Royalty Rate, Franchisor ID, and Franchisee ID are required.")
            return
            
        agreement_id = self.tree.item(selected_item, "values")[0]

        try:
            cursor = self.db.cursor()
            query = "UPDATE franchise_agreement SET start_date=%s, end_date=%s, royalty_rate=%s, franchisor_id=%s, franchisee_id=%s WHERE agreement_id=%s"
            cursor.execute(query, (start_date, end_date, royalty_rate, franchisor_id, franchisee_id, agreement_id))
            self.db.commit()
            cursor.close()
            messagebox.showinfo("Success", "Agreement updated successfully.")
            self.load_agreements()
            self.clear_fields()
        except Exception as e:
            self.db.rollback()
            messagebox.showerror("Database Error", f"Failed to update agreement: {e}")

    def delete_agreement(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showerror("Selection Error", "Please select an agreement to delete.")
            return

        if not messagebox.askyesno("Confirm Delete", "Are you sure you want to delete the selected agreement?"):
            return

        agreement_id = self.tree.item(selected_item, "values")[0]

        try:
            cursor = self.db.cursor()
            query = "DELETE FROM franchise_agreement WHERE agreement_id = %s"
            cursor.execute(query, (agreement_id,))
            self.db.commit()
            cursor.close()
            messagebox.showinfo("Success", "Agreement deleted successfully.")
            self.load_agreements()
            self.clear_fields()
        except Exception as e:
            self.db.rollback()
            messagebox.showerror("Database Error", f"Failed to delete agreement: {e}")

    def on_agreement_select(self, event):
        selected_item = self.tree.selection()
        if not selected_item:
            return

        item = self.tree.item(selected_item)
        values = item['values']
        
        self.clear_fields()

        self.entries["Start Date (YYYY-MM-DD)"].insert(0, values[1])
        self.entries["End Date (YYYY-MM-DD)"].insert(0, values[2] if values[2] else "")
        self.entries["Royalty Rate (%)"].insert(0, values[3])
        self.entries["Franchisor ID"].insert(0, values[4])
        self.entries["Franchisee ID"].insert(0, values[5])

    def clear_fields(self):
        for entry in self.entries.values():
            entry.delete(0, tk.END)

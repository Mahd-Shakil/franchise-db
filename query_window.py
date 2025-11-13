import tkinter as tk
from tkinter import ttk, messagebox
import os

class QueryWindow(tk.Toplevel):
    def __init__(self, parent, db_connection):
        super().__init__(parent)
        self.db = db_connection
        self.title("Advanced Queries")
        self.geometry("1200x800")

        # --- Relational Algebra Statements ---
        self.ra_statements = {
            "Q1.sql": "Monthly sales per store with 3 month moving average and rank",
            "Q2.sql": "Top 3 products by revenue per store",
            "Q3.sql": "Products stocked but never sold (EXISTS anti-join)",
            "Q4.sql": "Orders with payment discrepancies",
            "Q5.sql": "Monthly royalties due per franchise (active agreements only)",
            "Q6.sql": "Days of cover (stock / avg daily sales last 30 days)"
        }

        # --- Main Frames ---
        control_frame = ttk.Frame(self, padding=10)
        control_frame.pack(fill=tk.X)

        ra_frame = ttk.LabelFrame(self, text="Relational Algebra", padding=10)
        ra_frame.pack(fill=tk.X, padx=10, pady=5)

        result_frame = ttk.LabelFrame(self, text="Query Results", padding=10)
        result_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

        # --- Query Buttons ---
        query_dir = 'queries'
        for filename in sorted(os.listdir(query_dir)):
            if filename.endswith('.sql'):
                btn = ttk.Button(control_frame, text=filename, command=lambda f=filename: self.run_query(f))
                btn.pack(side=tk.LEFT, padx=5, pady=5)

        # --- Relational Algebra Display ---
        self.ra_text = tk.Text(ra_frame, height=4, width=100, wrap=tk.WORD)
        self.ra_text.pack(fill=tk.X, expand=True)
        self.ra_text.insert(tk.END, "Select a query to see its Relational Algebra statement.")
        self.ra_text.config(state=tk.DISABLED)

        # --- Results TreeView ---
        self.tree = ttk.Treeview(result_frame, show="headings")
        self.tree.pack(fill=tk.BOTH, expand=True)
        
        # Add scrollbars
        vsb = ttk.Scrollbar(self.tree, orient="vertical", command=self.tree.yview)
        vsb.pack(side='right', fill='y')
        self.tree.configure(yscrollcommand=vsb.set)

        hsb = ttk.Scrollbar(self.tree, orient="horizontal", command=self.tree.xview)
        hsb.pack(side='bottom', fill='x')
        self.tree.configure(xscrollcommand=hsb.set)

    def run_query(self, filename):
        filepath = os.path.join('queries', filename)
        try:
            with open(filepath, 'r') as f:
                sql = f.read()
        except FileNotFoundError:
            messagebox.showerror("File Not Found", f"The file {filepath} was not found.")
            return
        except Exception as e:
            messagebox.showerror("File Error", f"An error occurred while reading the file:\n{e}")
            return

        # Display RA
        ra_statement = self.ra_statements.get(filename, f"Relational Algebra for {filename}: [Please add the RA statement here]")
        self.ra_text.config(state=tk.NORMAL)
        self.ra_text.delete("1.0", tk.END)
        self.ra_text.insert(tk.END, ra_statement)
        self.ra_text.config(state=tk.DISABLED)

        cursor = None
        try:
            # --- Dynamically update TreeView columns ---
            self.tree.delete(*self.tree.get_children())
            self.tree["columns"] = []
            
            # Split statements by semicolon and filter out empty ones
            statements = [s.strip() for s in sql.split(';') if s.strip()]
            
            for statement in statements:
                cursor = self.db.cursor()
                cursor.execute(statement)
                
                if cursor.description:
                    rows = cursor.fetchall()
                    
                    if not rows:
                        continue

                    column_names = [desc[0] for desc in cursor.description]
                    self.tree["columns"] = column_names
                    
                    for name in column_names:
                        self.tree.heading(name, text=name)
                        self.tree.column(name, anchor=tk.W, width=120)

                    for row in self.tree.get_children():
                        self.tree.delete(row)

                    for row in rows:
                        self.tree.insert("", tk.END, values=row)

            if not self.tree.get_children():
                messagebox.showinfo("No Results", "The query executed successfully but returned no results.")

        except Exception as e:
            messagebox.showerror("Database Error", f"An error occurred while running the query:\n{e}")
        finally:
            if cursor:
                cursor.close()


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
            # Query 1
            "Q1.sql": """Monthly sales per store with 3 month moving average and rank:

            M ← γ store_id, YM := DATEFMT(order_date_time,'%Y-%m'); SUM(total_amount)→sales (Orders)

            J ← M ⨝ M.store_id = Store.store_id (Store)

            MA ← γ J1.store_id, J1.ym, AVG(J2.sales)→ma_3
                    ( σ J2.ym ≥ J1.ym - 2_months ∧ J2.ym ≤ J1.ym 
                     ( J AS J1 × J AS J2 where J1.store_id = J2.store_id ) )

            RANKED ← γ J1.store_id, J1.ym, COUNT(J2.sales)→rnk
                    ( σ J2.sales > J1.sales 
                     ( J AS J1 × J AS J2 where J1.store_id = J2.store_id ) )

            Result ← π store_id, city, ym, sales, ma_3, rnk
                    ( MA ⨝ MA.store_id = RANKED.store_id ∧ MA.ym = RANKED.ym (RANKED) )""",

            # Query 2
            "Q2.sql": """Top 3 products by revenue per store:

            REV ← γ store_id, product_id; SUM(quantity * unit_price)→revenue
                ( Orders ⨝ Orders.order_id = Order_item.order_id (Order_item) )

            RN ← γ R1.store_id, R1.product_id, R1.revenue,
                (1 + COUNT(R2.revenue))→rn
            (
                σ R1.store_id = R2.store_id ∧ R2.revenue > R1.revenue
                    ( REV AS R1 × REV AS R2 )
            )

            TOP3 ← σ rn ≤ 3 (RN)

            JOINED ← TOP3 ⨝ TOP3.product_id = Product.product_id (Product)

            Result ← π store_id, product_id, name, revenue (JOINED)""",

            # Query 3
            "Q3.sql": """Products stocked but never sold (EXISTS anti-join):

            IP        ← Inventory ⨝ Inventory.product_id = Product.product_id (Product)

            OI        ← π product_id (Order_item)

            NOORDERS  ← IP − ( IP ⨝ IP.product_id = OI.product_id (OI) )

            Result    ← π product_id, name (NOORDERS)""",

            # Query 4
            "Q4.sql": """Orders with payment discrepancies:

            P_SUM      ← γ order_id; SUM(amount) → paid (Payment)

            O_PAID     ← π order_id, total_amount, paid
                            ( Orders ⨝ Orders.order_id = P_SUM.order_id (P_SUM) )

            O_NOPAY    ← π order_id, total_amount, 0 → paid
                            ( (π order_id, total_amount (Orders))
                                −
                            (π order_id, total_amount (O_PAID)) )

            ALL        ← O_PAID ∪ O_NOPAY

            RESULT     ← π order_id, total_amount, paid
                            ( σ paid ≠ total_amount (ALL) )""",

            # Query 5
            "Q5.sql": "Monthly royalties due per franchise (active agreements only)",
            
            # Query 6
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
        self.ra_text = tk.Text(ra_frame, height=20, width=100, wrap=tk.WORD)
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


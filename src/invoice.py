import tkinter as tk
from tkinter import ttk, messagebox
from database import get_connection

class InvoiceFrame(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.cart = []
        self.build_ui()
        self.load_items()

    def build_ui(self):
        title = tk.Label(self, text="Create Invoice", font=("Arial", 16, "bold"))
        title.pack(pady=10)

        # Customer name
        cust_frame = tk.Frame(self)
        cust_frame.pack(fill=tk.X, padx=10, pady=5)
        tk.Label(cust_frame, text="Customer Name:").pack(side=tk.LEFT)
        self.customer_entry = tk.Entry(cust_frame, width=30)
        self.customer_entry.pack(side=tk.LEFT, padx=5)

        # Item selector
        sel_frame = tk.Frame(self)
        sel_frame.pack(fill=tk.X, padx=10, pady=5)
        tk.Label(sel_frame, text="Item:").pack(side=tk.LEFT)
        self.item_var = tk.StringVar()
        self.item_dropdown = ttk.Combobox(sel_frame, textvariable=self.item_var, width=25)
        self.item_dropdown.pack(side=tk.LEFT, padx=5)

        tk.Label(sel_frame, text="Qty:").pack(side=tk.LEFT)
        self.qty_entry = tk.Entry(sel_frame, width=5)
        self.qty_entry.insert(0, "1")
        self.qty_entry.pack(side=tk.LEFT, padx=5)
        tk.Button(sel_frame, text="Add to Invoice", command=self.add_to_cart).pack(side=tk.LEFT, padx=5)

        # Cart list
        columns = ("Item", "Qty", "Unit Price", "Subtotal")
        self.cart_tree = ttk.Treeview(self, columns=columns, show="headings", height=8)
        for col in columns:
            self.cart_tree.heading(col, text=col)
            self.cart_tree.column(col, width=130)
        self.cart_tree.pack(padx=10, pady=5, fill=tk.BOTH, expand=True)

        # Total
        total_frame = tk.Frame(self)
        total_frame.pack(fill=tk.X, padx=10, pady=5)
        tk.Label(total_frame, text="Total:", font=("Arial", 12, "bold")).pack(side=tk.LEFT)
        self.total_label = tk.Label(total_frame, text="0.00", font=("Arial", 12))
        self.total_label.pack(side=tk.LEFT, padx=5)

        tk.Button(self, text="Save Invoice", command=self.save_invoice).pack(pady=10)

    def load_items(self):
        conn = get_connection()
        items = conn.execute("SELECT id, name, unit_price FROM items").fetchall()
        conn.close()
        self.items_data = {row["name"]: row for row in items}
        self.item_dropdown["values"] = list(self.items_data.keys())

    def add_to_cart(self):
        name = self.item_var.get()
        if name not in self.items_data:
            messagebox.showwarning("Warning", "Select a valid item.")
            return
        try:
            qty = int(self.qty_entry.get())
        except ValueError:
            messagebox.showerror("Error", "Quantity must be a number.")
            return

        item = self.items_data[name]
        subtotal = qty * item["unit_price"]
        self.cart.append({"id": item["id"], "name": name, "qty": qty,
                          "unit_price": item["unit_price"], "subtotal": subtotal})
        self.cart_tree.insert("", tk.END, values=(name, qty, item["unit_price"], f"{subtotal:.2f}"))
        self.update_total()

    def update_total(self):
        total = sum(i["subtotal"] for i in self.cart)
        self.total_label.config(text=f"{total:.2f}")

    def save_invoice(self):
        customer = self.customer_entry.get().strip()
        if not customer:
            messagebox.showwarning("Warning", "Enter customer name.")
            return
        if not self.cart:
            messagebox.showwarning("Warning", "Add at least one item.")
            return

        total = sum(i["subtotal"] for i in self.cart)
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO invoices (customer_name, total) VALUES (?, ?)", (customer, total))
        invoice_id = cursor.lastrowid
        for item in self.cart:
            cursor.execute(
                "INSERT INTO invoice_items (invoice_id, item_id, quantity, unit_price) VALUES (?, ?, ?, ?)",
                (invoice_id, item["id"], item["qty"], item["unit_price"])
            )
        conn.commit()
        conn.close()

        messagebox.showinfo("Success", f"Invoice #{invoice_id} saved! Total: {total:.2f}")
        self.cart.clear()
        for row in self.cart_tree.get_children():
            self.cart_tree.delete(row)
        self.total_label.config(text="0.00")
        self.customer_entry.delete(0, tk.END)
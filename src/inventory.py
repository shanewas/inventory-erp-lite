import tkinter as tk
from tkinter import ttk, messagebox
from database import get_connection, init_db

class InventoryFrame(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.build_ui()
        self.load_items()

    def build_ui(self):
        title = tk.Label(self, text="Inventory", font=("Arial", 16, "bold"))
        title.pack(pady=10)

        columns = ("ID", "Name", "Category", "Quantity", "Unit Price")
        self.tree = ttk.Treeview(self, columns=columns, show="headings", height=15)

        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=120)

        self.tree.pack(padx=10, pady=5, fill=tk.BOTH, expand=True)

        btn_frame = tk.Frame(self)
        btn_frame.pack(pady=5)

        tk.Button(btn_frame, text="Add Item", command=self.open_add_dialog).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Delete Selected", command=self.delete_item).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Refresh", command=self.load_items).pack(side=tk.LEFT, padx=5)

    def load_items(self):
        for row in self.tree.get_children():
            self.tree.delete(row)

        conn = get_connection()
        items = conn.execute("SELECT id, name, category, quantity, unit_price FROM items").fetchall()
        conn.close()

        for item in items:
            self.tree.insert("", tk.END, values=tuple(item))

    def open_add_dialog(self):
        dialog = tk.Toplevel(self)
        dialog.title("Add Item")
        dialog.geometry("300x320")

        fields = ["Name", "Category", "Quantity", "Unit Price", "Low Stock Threshold"]
        entries = {}

        for field in fields:
            tk.Label(dialog, text=field).pack(pady=2)
            entry = tk.Entry(dialog)
            entry.pack(pady=2)
            entries[field] = entry

        def save():
            try:
                conn = get_connection()
                conn.execute(
                    "INSERT INTO items (name, category, quantity, unit_price, low_stock_threshold) VALUES (?, ?, ?, ?, ?)",
                    (
                        entries["Name"].get(),
                        entries["Category"].get(),
                        int(entries["Quantity"].get()),
                        float(entries["Unit Price"].get()),
                        int(entries["Low Stock Threshold"].get() or 5)
                    )
                )
                conn.commit()
                conn.close()
                self.load_items()
                dialog.destroy()
            except Exception as e:
                messagebox.showerror("Error", str(e))

        tk.Button(dialog, text="Save", command=save).pack(pady=10)

    def delete_item(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Select an item first.")
            return

        item_id = self.tree.item(selected[0])["values"][0]
        if messagebox.askyesno("Confirm", "Delete this item?"):
            conn = get_connection()
            conn.execute("DELETE FROM items WHERE id = ?", (item_id,))
            conn.commit()
            conn.close()
            self.load_items()
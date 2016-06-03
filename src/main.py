import tkinter as tk
from tkinter import ttk
from database import init_db
from inventory import InventoryFrame
from invoice import InvoiceFrame

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Inventory ERP Lite")
        self.geometry("800x600")
        self.resizable(True, True)

        init_db()
        self.build_ui()

    def build_ui(self):
        # Top navigation bar
        nav = tk.Frame(self, bg="#2c3e50", height=45)
        nav.pack(fill=tk.X)
        nav.pack_propagate(False)

        tk.Label(nav, text="Inventory ERP Lite", bg="#2c3e50", fg="white",
                 font=("Arial", 13, "bold")).pack(side=tk.LEFT, padx=15)

        btn_style = {"bg": "#2c3e50", "fg": "white", "relief": tk.FLAT,
                     "font": ("Arial", 10), "cursor": "hand2", "padx": 10}

        tk.Button(nav, text="Dashboard", command=lambda: self.show(0), **btn_style).pack(side=tk.LEFT)
        tk.Button(nav, text="Inventory", command=lambda: self.show(1), **btn_style).pack(side=tk.LEFT)
        tk.Button(nav, text="Invoices", command=lambda: self.show(2), **btn_style).pack(side=tk.LEFT)
        tk.Button(nav, text="Reports", command=lambda: self.show(3), **btn_style).pack(side=tk.LEFT)

        # Page container
        self.container = tk.Frame(self)
        self.container.pack(fill=tk.BOTH, expand=True)

        # Pages
        self.pages = [
            DashboardFrame(self.container),
            InventoryFrame(self.container),
            InvoiceFrame(self.container),
            ReportsFrame(self.container),
        ]

        for page in self.pages:
            page.place(relwidth=1, relheight=1)

        self.show(0)

    def show(self, index):
        self.pages[index].lift()


class DashboardFrame(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.build_ui()

    def build_ui(self):
        tk.Label(self, text="Dashboard", font=("Arial", 16, "bold")).pack(pady=20)

        self.stats_frame = tk.Frame(self)
        self.stats_frame.pack(pady=10)

        # Low stock alert section
        tk.Label(self, text="Low Stock Alerts", font=("Arial", 12, "bold"),
                 fg="#e74c3c").pack(pady=(20, 5))

        columns = ("Item", "Category", "Current Qty", "Threshold")
        self.alert_tree = ttk.Treeview(self, columns=columns, show="headings", height=6)
        for col in columns:
            self.alert_tree.heading(col, text=col)
            self.alert_tree.column(col, width=150)
        self.alert_tree.pack(padx=10, fill=tk.X)

        tk.Button(self, text="Refresh Dashboard", command=self.refresh).pack(pady=10)

        self.refresh()

    def refresh(self):
        from database import get_connection
        for widget in self.stats_frame.winfo_children():
            widget.destroy()

        conn = get_connection()
        total_items = conn.execute("SELECT COUNT(*) FROM items").fetchone()[0]
        low_stock_count = conn.execute(
            "SELECT COUNT(*) FROM items WHERE quantity <= low_stock_threshold"
        ).fetchone()[0]
        total_invoices = conn.execute("SELECT COUNT(*) FROM invoices").fetchone()[0]

        low_stock_items = conn.execute(
            "SELECT name, category, quantity, low_stock_threshold FROM items WHERE quantity <= low_stock_threshold"
        ).fetchall()
        conn.close()

        # Stat cards
        stats = [
            ("Total Items", total_items, "#3498db"),
            ("Low Stock Alerts", low_stock_count, "#e74c3c"),
            ("Total Invoices", total_invoices, "#2ecc71"),
        ]

        for label, value, color in stats:
            card = tk.Frame(self.stats_frame, bg=color, width=180, height=100)
            card.pack(side=tk.LEFT, padx=15, pady=10)
            card.pack_propagate(False)
            tk.Label(card, text=str(value), bg=color, fg="white",
                     font=("Arial", 28, "bold")).pack(expand=True)
            tk.Label(card, text=label, bg=color, fg="white",
                     font=("Arial", 10)).pack(pady=5)

        # Populate alert table
        for row in self.alert_tree.get_children():
            self.alert_tree.delete(row)

        if low_stock_items:
            for item in low_stock_items:
                self.alert_tree.insert("", tk.END, values=tuple(item))
        else:
            self.alert_tree.insert("", tk.END, values=("All items sufficiently stocked", "", "", ""))

class ReportsFrame(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.build_ui()

    def build_ui(self):
        tk.Label(self, text="Sales Report", font=("Arial", 16, "bold")).pack(pady=10)

        columns = ("Invoice ID", "Customer", "Total", "Date")
        self.tree = ttk.Treeview(self, columns=columns, show="headings", height=15)
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=160)
        self.tree.pack(padx=10, pady=5, fill=tk.BOTH, expand=True)

        tk.Button(self, text="Load Report", command=self.load_report).pack(pady=5)

    def load_report(self):
        from database import get_connection
        for row in self.tree.get_children():
            self.tree.delete(row)

        conn = get_connection()
        rows = conn.execute(
            "SELECT id, customer_name, total, created_at FROM invoices ORDER BY created_at DESC"
        ).fetchall()
        conn.close()

        for row in rows:
            self.tree.insert("", tk.END, values=tuple(row))


if __name__ == "__main__":
    app = App()
    app.mainloop()
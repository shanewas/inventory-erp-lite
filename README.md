# Inventory ERP Lite

> A lightweight inventory and invoicing desktop app built with Python and SQLite. No external dependencies — runs on Python's standard library alone.

[![Python 3](https://img.shields.io/badge/python-3.x-blue)](https://python.org)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

## What it does

```
Inventory → Add/Delete items, track stock levels, low-stock alerts
    │
Invoices → Select items, set quantities, generate invoices
    │
Dashboard → Live stats, revenue summary, low stock warnings
    │
Reports → Sales by customer, revenue breakdown
```

A complete internal tool for small businesses — handles the full cycle from stock management to invoice generation and reporting. Built during the NeonSofts startup era (2015–2016) and used in production by a real business.

---

## Tech stack

- **Python 3** — core language, no pip needed
- **Tkinter** — native GUI, no external GUI libraries
- **SQLite** — zero-config local database (one `.db` file, no server)

---

## How to run

```bash
git clone https://github.com/shanewas/inventory-erp-lite.git
cd inventory-erp-lite
python src/main.py
```

No installation, no dependencies, no server. Just Python and you're running.

---

## Features

### Dashboard
- Live item count and total inventory value
- Low stock alerts (configurable threshold per item)
- Recent revenue summary

### Inventory management
- Add/delete items with name, category, quantity, unit price
- Set per-item low stock threshold
- Search/filter by name or category
- Real-time stock level tracking

### Invoice creation
- Select items from inventory, set quantities
- Auto-calculate line totals and invoice total
- Save invoices with customer name and timestamp
- Invoice history with full line-item breakdown

### Reports
- Sales report with customer filter
- Revenue summary by period
- Export-ready data (SQLite — open in any DB tool)

---

## Project structure

```
inventory-erp-lite/
├── src/
│   ├── main.py         # App entry — Tkinter window + navigation
│   ├── database.py     # SQLite connection + schema initialization
│   ├── inventory.py    # Inventory management frame (add/delete/list)
│   ├── invoice.py       # Invoice creation frame (cart + checkout)
│   └── reports.py       # Sales reporting (filtered by customer/date)
├── assets/
│   └── dashboard.png   # Dashboard screenshot
├── data/                # Created at runtime — SQLite DB lives here
└── README.md
```

---

## Database schema

```sql
items(id, name, category, quantity, unit_price, low_stock_threshold, created_at)
invoices(id, customer_name, total, created_at)
invoice_items(id, invoice_id, item_id, quantity, unit_price)
```

All data stored in `data/inventory.db` (created automatically on first run).

---

## Screenshots

> Dashboard — item stats, low stock warnings, revenue overview

![dashboard](assets/dashboard.png)

---

## What this project shows

- **Tkinter desktop GUI** — multi-frame navigation, tree views, dialogs, form validation
- **SQLite database design** — normalized schema, foreign keys, transactions
- **Business logic** — inventory math, invoice total calculation, low-stock detection
- **Production use** — ran in a real small business, not just a portfolio demo
- **Startup thinking** — built with constraints (no budget for licensed tools), focused on what matters

---

*No pip install required. Python standard library only. Works on Windows and Linux.*
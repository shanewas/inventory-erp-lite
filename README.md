# inventory-erp-lite

A lightweight inventory and invoicing desktop app built during my startup days at NeonSofts (2015–2016).

Built with Python and SQLite — no external dependencies required beyond the standard library.

## What it does

- Manage inventory items (add, delete, track stock levels)
- Create invoices and calculate totals
- Dashboard with live stats and low stock alerts
- Sales report with customer filter and revenue summary

## Tech Stack

- Python 3
- Tkinter (GUI)
- SQLite (local database)

## How to Run
```bash
git clone https://github.com/shanewas/inventory-erp-lite.git
cd inventory-erp-lite
python src/main.py
```

No pip installs needed. Everything uses Python's standard library.

## Screenshots

> Dashboard showing item stats and low stock alerts

![dashboard](assets/dashboard.png)

## Notes

This was built as an internal tool for a small startup. It handles the basics —
inventory tracking, invoice generation, and simple reporting. Nothing fancy,
but it got the job done.
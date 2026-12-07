# Retail Analytics Sandbox
A fictional e-commerce dataset for practicing with Devin. All names and emails are synthetic.

## Quick start
Requires Python 3.10+. Run `python load_data.py` to create a local SQLite database (`retail.db`). Run `python -m pip install -r requirements.txt` then `python -m pytest` to test. No credentials or paid services required.

## Tables
- `customers`: 100 fictional customers
- `products`: 30 fictional products
- `orders`: 500 orders, with completed, cancelled, and refunded statuses
- `order_items`: 1–4 items per order, with prices captured at purchase

## Devin exercises
1. Add queries for monthly revenue and average order value; count only completed orders.
2. Find the top five products by completed-order revenue.
3. Add data-quality tests for orphan order items, missing customers, and negative prices.
4. Build a lightweight dashboard with monthly sales and category revenue.
5. Add customer spending segments and unit tests.

Ask Devin to create a branch, run tests, and open a pull request for each exercise.

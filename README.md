# Project Studio – Inventory Management System

## 1. Project Overview
A menu-driven Python command-line application for managing retail inventory. It stores data in JSON files and uses Python lists and dictionaries to perform database-like operations. No SQL database server is used.

## 2. Objectives
- Maintain categories, suppliers and products.
- Record purchases and sales with multiple line items.
- Update stock and preserve a stock movement history.
- Search, filter, sort and generate inventory and transaction reports.

## 3. Features
- Category and supplier add, view, search, update and safe delete.
- Product management with category and supplier foreign-key validation.
- Purchase entry with subtotals, total calculation and stock-in movements.
- Sales entry with insufficient-stock checks, receipt and stock-out movements.
- Manual stock adjustment with a reason and movement history.
- Product relationship reports, filtering, sorting and analytics.
- JSON persistence, generated numeric IDs and input/error handling.

## 4. Database Design and Entities
The project uses eight JSON entities:
1. Categories: `category_id` (PK), `category_name`, `description`.
2. Suppliers: `supplier_id` (PK), `supplier_name`, `contact_person`, `phone`, `email`, `address`.
3. Products: `product_id` (PK), `product_name`, `category_id` (FK), `supplier_id` (FK), `purchase_price`, `selling_price`, `quantity`, `reorder_level`, `created_at`.
4. Purchases: `purchase_id` (PK), `supplier_id` (FK), `purchase_date`, `total_amount`, `status`.
5. Purchase Items: `purchase_item_id` (PK), `purchase_id` (FK), `product_id` (FK), `quantity`, `unit_cost`, `subtotal`.
6. Sales: `sale_id` (PK), `customer_name`, `sale_date`, `total_amount`.
7. Sale Items: `sale_item_id` (PK), `sale_id` (FK), `product_id` (FK), `quantity`, `unit_price`, `subtotal`.
8. Stock Movements: `movement_id` (PK), `product_id` (FK), `movement_type`, `quantity`, `reference_id`, `movement_date`, `remarks`.

### Relationships
- Category 1:M Products.
- Supplier 1:M Products and Supplier 1:M Purchases.
- Purchase 1:M Purchase Items; Product 1:M Purchase Items.
- Sale 1:M Sale Items; Product 1:M Sale Items.
- Product 1:M Stock Movements.
- Purchases and Products are M:N through Purchase Items; Sales and Products are M:N through Sale Items.

**ERD:** See `database_design/inventory_erd.mmd`. Render this Mermaid file in a Mermaid-compatible editor and export a PNG as `database_design/inventory_erd.png` before final submission if your instructor requires a PNG image.

## 5. Join Operations and Examples
The application matches foreign-key values across lists of dictionaries:
- Product → Category and Supplier names in product listing and relationship report.
- Purchase → Supplier → Purchase Items → Products in purchase relationship report.
- Sale → Sale Items → Products in sale detail report.
- Product → Stock Movements in movement history.
These are in-memory join-like operations; records store IDs rather than duplicated entity details.

## 6. Filtering and Sorting
Filtering options include category, supplier, selling-price range, available stock, low stock and out of stock. Sorting options include product name A–Z/Z–A, selling price ascending/descending and quantity ascending/descending. Python's `sorted()` is used for sorting.

## 7. Python Concepts Used
Variables, strings, numbers, lists, dictionaries, list comprehensions, nested iteration, functions, loops, conditions, exceptions, modules, file handling, JSON serialization and sorting with `sorted()`.

## 8. Project Structure
```text
python-project-studio-inventory/
├── main.py
├── data/                    # Eight JSON data files
├── models/                  # Model package
├── services/                # Application logic by module
├── database_design/         # ERD source
├── screenshots/             # Add genuine application screenshots
├── tests/                   # Unit tests
├── README.md
└── .gitignore
```

## 9. Installation and Execution
Requirements: Python 3.10 or newer. No third-party package is required.
```bash
git clone <your-public-repository-url>
cd python-project-studio-inventory
python main.py
```
Run tests:
```bash
python -m unittest discover -s tests -v
```

## 10. Sample Input and Output
Example product:
```text
Product name: Notebook
Category ID: 1
Supplier ID: 1
Purchase price: 80
Selling price: 100
Opening quantity: 20
Reorder level: 5
Product added.
```
Example sale receipt:
```text
========== SALES RECEIPT ==========
Sale: 1 | Customer: Walk-in | 2026-12-29T10:00:00
Notebook | 2 x 100.00 = 200.00
TOTAL: 200.00
Sale completed and stock reduced.
```
These are illustrative examples. Capture actual output from your own run for the submitted screenshots.

## 11. Screenshots
Save genuine screenshots from your running application in `screenshots/`. Recommended captures:
1. Main menu.
2. Category add and list.
3. Supplier add and list.
4. Product list showing category and supplier names.
5. Purchase history and purchase details.
6. Sales receipt and sales history.
7. Stock view, adjustment and movement history.
8. Relationship report.
9. Filtering/sorting output.
10. Inventory, sales and purchase reports.
11. JSON files containing saved records.
Do not submit illustrative text as screenshots; capture your actual program.

## 12. Testing
Automated utility tests:
- Generate first ID for an empty list.
- Generate next ID from existing records.
- Find a record using a string ID.
- Return `None` when no record matches.

Manual tests to perform and record as Pass/Fail:
- Add a category and reject a duplicate category name.
- Prevent deletion of a category linked to a product.
- Reject invalid category/supplier foreign keys for a product.
- Purchase increases product quantity and creates an IN movement.
- Sale rejects quantity above available stock; confirmed sale decreases stock and creates an OUT movement.
- Stock adjustment requires a reason and creates an ADJUSTMENT movement.
- Verify JSON files retain records after closing and reopening the application.

Only mark tests Pass after you have actually performed them. Add your observed results to this section before submission.

## 13. Limitations and Future Improvements
- This is a local single-user CLI application; it does not provide multi-user access control.
- JSON files are suitable for this assignment but are not intended for high-concurrency production use.
- Future work could include a graphical interface, exportable PDF/CSV reports, backups and stronger automated integration tests.

## 14. Author
- Full Name: **[Enter your full name]**
- GitHub Username: **[Enter your GitHub username]**
- Email: **[Enter your academic or preferred email]**

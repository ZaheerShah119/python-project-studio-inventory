from datetime import datetime
from services.data_service import generate_id, save_record, update_record, save_all_data

def add_product(data):
    name = input("Product name: ").strip()
    cid, sid = input("Category ID: ").strip(), input("Supplier ID: ").strip()
    if not name: print("Product name is required."); return
    if not any(str(c["category_id"]) == cid for c in data["categories"]): print("Invalid category."); return
    if not any(str(s["supplier_id"]) == sid for s in data["suppliers"]): print("Invalid supplier."); return
    try:
        purchase, selling = float(input("Purchase price: ")), float(input("Selling price: "))
        qty, reorder = int(input("Opening quantity: ")), int(input("Reorder level: "))
        if min(purchase, selling, qty, reorder) < 0: raise ValueError
    except ValueError: print("Enter valid non-negative prices and whole-number quantities."); return
    pid = generate_id(data["products"], "product_id")
    product = {"product_id": pid, "product_name": name, "category_id": int(cid), "supplier_id": int(sid),
               "purchase_price": purchase, "selling_price": selling, "quantity": qty, "reorder_level": reorder,
               "created_at": datetime.now().isoformat(timespec="seconds")}
    save_record(data, "products", product)
    if qty:
        save_record(data, "stock_movements", {"movement_id": generate_id(data["stock_movements"], "movement_id"),
            "product_id": pid, "movement_type": "IN", "quantity": qty, "reference_id": f"OPENING-{pid}",
            "movement_date": product["created_at"], "remarks": "Opening stock"})
    print("Product added.")

def view_products(data):
    if not data["products"]: print("No products found."); return
    for p in data["products"]:
        c = next((x["category_name"] for x in data["categories"] if x["category_id"] == p["category_id"]), "Unknown")
        s = next((x["supplier_name"] for x in data["suppliers"] if x["supplier_id"] == p["supplier_id"]), "Unknown")
        print(f'ID {p["product_id"]} | {p["product_name"]} | Category: {c} | Supplier: {s} | Buy: {p["purchase_price"]} | Sell: {p["selling_price"]} | Qty: {p["quantity"]} | Reorder: {p["reorder_level"]}')

def search_product(data):
    q = input("Search product ID or name: ").strip().casefold()
    found = [p for p in data["products"] if str(p["product_id"]) == q or q in p["product_name"].casefold()]
    for p in found: print(p)
    if not found: print("No matching product.")

def update_product(data):
    pid = input("Product ID: ").strip()
    p = next((x for x in data["products"] if str(x["product_id"]) == pid), None)
    if not p: print("Product not found."); return
    updates = {}
    name = input("New name (Enter keeps current): ").strip()
    if name: updates["product_name"] = name
    for field, entity, key in [("category_id", "categories", "category_id"), ("supplier_id", "suppliers", "supplier_id")]:
        value = input(f"New {field} (Enter keeps current): ").strip()
        if value:
            if not any(str(x[key]) == value for x in data[entity]): print(f"Invalid {field}."); return
            updates[field] = int(value)
    for field in ("purchase_price", "selling_price", "reorder_level"):
        value = input(f"New {field} (Enter keeps current): ").strip()
        if value:
            try:
                number = float(value) if "price" in field else int(value)
                if number < 0: raise ValueError
                updates[field] = number
            except ValueError: print("Invalid non-negative value."); return
    if updates: update_record(data, "products", "product_id", pid, updates); print("Product updated.")
    else: print("No changes made.")

def delete_product(data):
    pid = input("Product ID: ").strip()
    if not any(str(p["product_id"]) == pid for p in data["products"]): print("Product not found."); return
    if any(str(i["product_id"]) == pid for e in ("purchase_items", "sale_items") for i in data[e]):
        print("Cannot delete: product has transaction history."); return
    data["products"] = [p for p in data["products"] if str(p["product_id"]) != pid]
    data["stock_movements"] = [m for m in data["stock_movements"] if str(m["product_id"]) != pid]
    save_all_data(data); print("Product deleted.")

def product_menu(data):
    actions = {"1": add_product, "2": view_products, "3": search_product, "4": update_product, "5": delete_product}
    while True:
        print("\nPRODUCT MANAGEMENT\n1 Add\n2 View\n3 Search\n4 Update\n5 Delete\n0 Back")
        ch = input("Choice: ").strip()
        if ch == "0": return
        if ch in actions:
            try: actions[ch](data)
            except (ValueError, KeyError, OSError) as exc: print("Error:", exc)
        else: print("Invalid choice.")

from datetime import datetime
from services.data_service import generate_id, save_record, save_all_data

def view_stock(data):
    if not data["products"]: print("No products."); return
    for p in data["products"]:
        status = "OUT OF STOCK" if p["quantity"] == 0 else "LOW STOCK" if p["quantity"] <= p["reorder_level"] else "AVAILABLE"
        print(f'{p["product_id"]} | {p["product_name"]} | Qty {p["quantity"]} | {status}')

def adjust_stock(data):
    pid = input("Product ID: ").strip()
    p = next((x for x in data["products"] if str(x["product_id"]) == pid), None)
    if not p: print("Product not found."); return
    try:
        new_qty = int(input("New quantity: "))
        if new_qty < 0: raise ValueError
    except ValueError: print("Enter a non-negative whole number."); return
    reason = input("Reason: ").strip()
    if not reason: print("Reason is required."); return
    delta = new_qty - p["quantity"]
    if delta == 0: print("No stock change."); return
    now = datetime.now().isoformat(timespec="seconds")
    p["quantity"] = new_qty
    save_record(data, "stock_movements", {"movement_id": generate_id(data["stock_movements"], "movement_id"),
        "product_id": p["product_id"], "movement_type": "ADJUSTMENT", "quantity": abs(delta),
        "reference_id": f"ADJUST-{pid}", "movement_date": now, "remarks": reason})
    save_all_data(data); print("Stock adjustment saved.")

def low_stock(data):
    found = [p for p in data["products"] if p["quantity"] <= p["reorder_level"]]
    if not found: print("No low/out-of-stock products."); return
    for p in found: print(f'{p["product_name"]} | Qty {p["quantity"]} | Reorder {p["reorder_level"]}')

def movement_history(data):
    if not data["stock_movements"]: print("No movements."); return
    for m in data["stock_movements"]:
        p = next((p["product_name"] for p in data["products"] if p["product_id"] == m["product_id"]), "Unknown")
        print(f'{m["movement_id"]} | {p} | {m["movement_type"]} | {m["quantity"]} | {m["movement_date"]} | {m["remarks"]}')

def product_movement_history(data):
    pid = input("Product ID: ").strip()
    if not any(str(p["product_id"]) == pid for p in data["products"]): print("Product not found."); return
    found = [m for m in data["stock_movements"] if str(m["product_id"]) == pid]
    for m in found: print(m)
    if not found: print("No movements for this product.")

def stock_menu(data):
    actions = {"1": view_stock, "2": adjust_stock, "3": low_stock, "4": movement_history, "5": product_movement_history}
    while True:
        print("\nSTOCK MANAGEMENT\n1 View stock\n2 Adjust stock\n3 Low/out of stock\n4 Movement history\n5 Product movement history\n0 Back")
        ch = input("Choice: ").strip()
        if ch == "0": return
        if ch in actions:
            try: actions[ch](data)
            except (ValueError, KeyError, OSError) as exc: print("Error:", exc)
        else: print("Invalid choice.")

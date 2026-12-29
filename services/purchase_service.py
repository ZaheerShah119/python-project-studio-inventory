from datetime import datetime
from services.data_service import generate_id, save_record, save_all_data

def create_purchase(data):
    sid = input("Supplier ID: ").strip()
    if not any(str(s["supplier_id"]) == sid for s in data["suppliers"]): print("Supplier not found."); return
    items, total = [], 0.0
    while True:
        pid = input("Product ID (Enter to finish): ").strip()
        if not pid: break
        p = next((x for x in data["products"] if str(x["product_id"]) == pid), None)
        if not p: print("Product not found."); continue
        try:
            qty, cost = int(input("Quantity: ")), float(input("Unit cost: "))
            if qty <= 0 or cost < 0: raise ValueError
        except ValueError: print("Invalid quantity or cost."); continue
        sub = qty * cost; items.append({"product_id": p["product_id"], "quantity": qty, "unit_cost": cost, "subtotal": sub}); total += sub
    if not items: print("Purchase cancelled: no items."); return
    print(f"Purchase total: {total:.2f}")
    if input("Confirm? (y/n): ").strip().casefold() != "y": print("Cancelled."); return
    now = datetime.now().isoformat(timespec="seconds"); purchase_id = generate_id(data["purchases"], "purchase_id")
    save_record(data, "purchases", {"purchase_id": purchase_id, "supplier_id": int(sid), "purchase_date": now, "total_amount": total, "status": "Received"})
    for item in items:
        item["purchase_item_id"] = generate_id(data["purchase_items"], "purchase_item_id"); item["purchase_id"] = purchase_id
        save_record(data, "purchase_items", item)
        product = next(p for p in data["products"] if p["product_id"] == item["product_id"])
        product["quantity"] += item["quantity"]
        save_record(data, "stock_movements", {"movement_id": generate_id(data["stock_movements"], "movement_id"), "product_id": item["product_id"],
            "movement_type": "IN", "quantity": item["quantity"], "reference_id": purchase_id, "movement_date": now, "remarks": "Purchase received"})
    save_all_data(data); print("Purchase completed and stock increased.")

def purchase_history(data):
    for x in data["purchases"]:
        supplier = next((s["supplier_name"] for s in data["suppliers"] if s["supplier_id"] == x["supplier_id"]), "Unknown")
        print(f'Purchase {x["purchase_id"]} | {supplier} | {x["purchase_date"]} | {x["total_amount"]:.2f} | {x["status"]}')
    if not data["purchases"]: print("No purchase history.")

def purchase_details(data):
    value = input("Purchase ID: ").strip()
    found = False
    for item in data["purchase_items"]:
        if str(item["purchase_id"]) == value:
            p = next((p for p in data["products"] if p["product_id"] == item["product_id"]), None)
            print(f'{p["product_name"] if p else "Unknown"} | Qty {item["quantity"]} | Cost {item["unit_cost"]} | Subtotal {item["subtotal"]}')
            found = True
    if not found: print("No purchase items found.")

def purchase_menu(data):
    while True:
        print("\nPURCHASE MANAGEMENT\n1 Create purchase\n2 Purchase history\n3 Purchase details\n0 Back")
        ch = input("Choice: ").strip()
        try:
            if ch == "1": create_purchase(data)
            elif ch == "2": purchase_history(data)
            elif ch == "3": purchase_details(data)
            elif ch == "0": return
            else: print("Invalid choice.")
        except (ValueError, KeyError, OSError, StopIteration) as exc: print("Error:", exc)

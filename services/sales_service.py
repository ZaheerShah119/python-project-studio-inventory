from datetime import datetime
from services.data_service import generate_id, save_record, save_all_data

def create_sale(data):
    customer = input("Customer name: ").strip()
    if not customer: print("Customer name is required."); return
    items, total = [], 0.0
    while True:
        pid = input("Product ID (Enter to finish): ").strip()
        if not pid: break
        p = next((x for x in data["products"] if str(x["product_id"]) == pid), None)
        if not p: print("Product not found."); continue
        try:
            qty = int(input("Quantity: "))
            already = sum(i["quantity"] for i in items if i["product_id"] == p["product_id"])
            if qty <= 0 or qty + already > p["quantity"]: raise ValueError
        except ValueError: print("Invalid quantity or insufficient stock."); continue
        price = float(p["selling_price"]); sub = qty * price
        items.append({"product_id": p["product_id"], "quantity": qty, "unit_price": price, "subtotal": sub}); total += sub
    if not items: print("Sale cancelled: no items."); return
    print(f"Sale total: {total:.2f}")
    if input("Confirm sale? (y/n): ").strip().casefold() != "y": print("Cancelled."); return
    now = datetime.now().isoformat(timespec="seconds"); sale_id = generate_id(data["sales"], "sale_id")
    save_record(data, "sales", {"sale_id": sale_id, "customer_name": customer, "sale_date": now, "total_amount": total})
    print("\n========== SALES RECEIPT ==========")
    print(f"Sale: {sale_id} | Customer: {customer} | {now}")
    for item in items:
        item["sale_item_id"] = generate_id(data["sale_items"], "sale_item_id"); item["sale_id"] = sale_id
        save_record(data, "sale_items", item)
        p = next(p for p in data["products"] if p["product_id"] == item["product_id"]); p["quantity"] -= item["quantity"]
        save_record(data, "stock_movements", {"movement_id": generate_id(data["stock_movements"], "movement_id"), "product_id": item["product_id"],
            "movement_type": "OUT", "quantity": item["quantity"], "reference_id": sale_id, "movement_date": now, "remarks": "Product sold"})
        print(f'{p["product_name"]} | {item["quantity"]} x {item["unit_price"]:.2f} = {item["subtotal"]:.2f}')
    print("-" * 35, f"\nTOTAL: {total:.2f}\n" + "=" * 35)
    save_all_data(data); print("Sale completed and stock reduced.")

def sales_history(data):
    if not data["sales"]: print("No sales history."); return
    for s in data["sales"]: print(f'Sale {s["sale_id"]} | {s["customer_name"]} | {s["sale_date"]} | {s["total_amount"]:.2f}')

def sale_details(data):
    sid = input("Sale ID: ").strip(); found = False
    for i in data["sale_items"]:
        if str(i["sale_id"]) == sid:
            p = next((p for p in data["products"] if p["product_id"] == i["product_id"]), None)
            print(f'{p["product_name"] if p else "Unknown"} | Qty {i["quantity"]} | Price {i["unit_price"]} | Subtotal {i["subtotal"]}')
            found = True
    if not found: print("No sale items found.")

def sales_menu(data):
    while True:
        print("\nSALES MANAGEMENT\n1 Create sale\n2 Sales history\n3 Sale details\n0 Back")
        ch = input("Choice: ").strip()
        try:
            if ch == "1": create_sale(data)
            elif ch == "2": sales_history(data)
            elif ch == "3": sale_details(data)
            elif ch == "0": return
            else: print("Invalid choice.")
        except (ValueError, KeyError, OSError, StopIteration) as exc: print("Error:", exc)

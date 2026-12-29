def product_relationships(data):
    print("\nPRODUCT + CATEGORY + SUPPLIER")
    for p in data["products"]:
        c = next((x["category_name"] for x in data["categories"] if x["category_id"] == p["category_id"]), "Unknown")
        s = next((x["supplier_name"] for x in data["suppliers"] if x["supplier_id"] == p["supplier_id"]), "Unknown")
        print(f'{p["product_name"]} | Category: {c} | Supplier: {s} | Qty: {p["quantity"]}')

def purchase_supplier_report(data):
    print("\nPURCHASE + SUPPLIER + ITEMS + PRODUCTS")
    for purchase in data["purchases"]:
        s = next((x["supplier_name"] for x in data["suppliers"] if x["supplier_id"] == purchase["supplier_id"]), "Unknown")
        print(f'Purchase {purchase["purchase_id"]} | {s} | Total {purchase["total_amount"]}')
        for item in data["purchase_items"]:
            if item["purchase_id"] == purchase["purchase_id"]:
                p = next((x["product_name"] for x in data["products"] if x["product_id"] == item["product_id"]), "Unknown")
                print(f'  {p} | Qty {item["quantity"]} | Subtotal {item["subtotal"]}')

def transaction_details(data):
    kind = input("1 Purchase items / 2 Sale items: ").strip()
    if kind == "1": items, fk, price = data["purchase_items"], "purchase_id", "unit_cost"
    elif kind == "2": items, fk, price = data["sale_items"], "sale_id", "unit_price"
    else: print("Invalid choice."); return
    tid = input("Transaction ID: ").strip(); found = False
    for i in items:
        if str(i[fk]) == tid:
            p = next((x["product_name"] for x in data["products"] if x["product_id"] == i["product_id"]), "Unknown")
            print(f'{p} | Qty {i["quantity"]} | {price}: {i[price]} | Subtotal {i["subtotal"]}')
            found = True
    if not found: print("No matching items.")

def filtering_and_sorting(data):
    products = data["products"][:]
    if not products: print("No products to filter."); return
    print("\n1 Category  2 Supplier  3 Price range  4 Available  5 Low stock  6 Out of stock")
    print("7 Name A-Z  8 Name Z-A  9 Price ascending  10 Price descending  11 Qty ascending  12 Qty descending")
    ch = input("Choice: ").strip()
    try:
        if ch == "1":
            v = input("Category ID: ").strip(); products = [p for p in products if str(p["category_id"]) == v]
        elif ch == "2":
            v = input("Supplier ID: ").strip(); products = [p for p in products if str(p["supplier_id"]) == v]
        elif ch == "3":
            lo, hi = float(input("Minimum: ")), float(input("Maximum: "))
            if lo > hi: raise ValueError("Minimum must not exceed maximum.")
            products = [p for p in products if lo <= p["selling_price"] <= hi]
        elif ch == "4": products = [p for p in products if p["quantity"] > p["reorder_level"]]
        elif ch == "5": products = [p for p in products if 0 < p["quantity"] <= p["reorder_level"]]
        elif ch == "6": products = [p for p in products if p["quantity"] == 0]
        elif ch == "7": products = sorted(products, key=lambda x: x["product_name"].casefold())
        elif ch == "8": products = sorted(products, key=lambda x: x["product_name"].casefold(), reverse=True)
        elif ch == "9": products = sorted(products, key=lambda x: x["selling_price"])
        elif ch == "10": products = sorted(products, key=lambda x: x["selling_price"], reverse=True)
        elif ch == "11": products = sorted(products, key=lambda x: x["quantity"])
        elif ch == "12": products = sorted(products, key=lambda x: x["quantity"], reverse=True)
        else: print("Invalid choice."); return
    except ValueError as exc: print("Invalid filter:", exc); return
    if not products: print("No matching products."); return
    for p in products: print(f'{p["product_id"]} | {p["product_name"]} | Price {p["selling_price"]} | Qty {p["quantity"]}')

def inventory_report(data):
    ps = data["products"]
    print("\nINVENTORY REPORT")
    print("Product count:", len(ps), "| Total quantity:", sum(p["quantity"] for p in ps))
    print("Purchase value:", round(sum(p["quantity"] * p["purchase_price"] for p in ps), 2))
    print("Potential selling value:", round(sum(p["quantity"] * p["selling_price"] for p in ps), 2))
    print("Low stock:", sum(0 < p["quantity"] <= p["reorder_level"] for p in ps))
    print("Out of stock:", sum(p["quantity"] == 0 for p in ps))
    if ps:
        print("Highest selling price:", max(ps, key=lambda p: p["selling_price"])["product_name"])
        print("Lowest selling price:", min(ps, key=lambda p: p["selling_price"])["product_name"])

def sales_report(data):
    sales = data["sales"]
    print("\nSALES REPORT")
    print("Number of sales:", len(sales), "| Revenue:", round(sum(s["total_amount"] for s in sales), 2))
    print("Units sold:", sum(i["quantity"] for i in data["sale_items"]))
    totals = {}
    for i in data["sale_items"]: totals[i["product_id"]] = totals.get(i["product_id"], 0) + i["quantity"]
    if totals:
        pid = max(totals, key=totals.get)
        p = next((p["product_name"] for p in data["products"] if p["product_id"] == pid), "Unknown")
        print("Best-selling product:", p, "| Units:", totals[pid])

def purchase_report(data):
    purchases = data["purchases"]
    print("\nPURCHASE REPORT")
    print("Number of purchases:", len(purchases), "| Expenditure:", round(sum(p["total_amount"] for p in purchases), 2))
    if purchases:
        top = max(purchases, key=lambda p: p["total_amount"])
        print("Highest purchase:", top["purchase_id"], "| Amount:", top["total_amount"])

def report_menu(data):
    actions = {"1": product_relationships, "2": purchase_supplier_report, "3": transaction_details,
               "4": filtering_and_sorting, "5": inventory_report, "6": sales_report, "7": purchase_report}
    while True:
        print("\nREPORTS & ANALYTICS\n1 Product/category/supplier join\n2 Purchase/supplier/items/products join\n3 Purchase or sale item details\n4 Filtering and sorting\n5 Inventory report\n6 Sales report\n7 Purchase report\n0 Back")
        ch = input("Choice: ").strip()
        if ch == "0": return
        if ch in actions:
            try: actions[ch](data)
            except (KeyError, ValueError, TypeError) as exc: print("Report error:", exc)
        else: print("Invalid choice.")

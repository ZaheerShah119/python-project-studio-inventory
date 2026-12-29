from services.data_service import generate_id, save_record, update_record, save_all_data

def add_supplier(data):
    fields = ["supplier_name", "contact_person", "phone", "email", "address"]
    record = {field: input(field.replace("_", " ").title() + ": ").strip() for field in fields}
    if not record["supplier_name"] or not record["phone"]:
        print("Supplier name and phone are required."); return
    if any(s["supplier_name"].casefold() == record["supplier_name"].casefold() for s in data["suppliers"]):
        print("Supplier already exists."); return
    record["supplier_id"] = generate_id(data["suppliers"], "supplier_id")
    save_record(data, "suppliers", record); print("Supplier added.")

def view_suppliers(data):
    if not data["suppliers"]: print("No suppliers found."); return
    for s in data["suppliers"]: print(s)

def search_supplier(data):
    q = input("Search supplier ID or name: ").strip().casefold()
    found = [s for s in data["suppliers"] if str(s["supplier_id"]) == q or q in s["supplier_name"].casefold()]
    for s in found: print(s)
    if not found: print("No matching supplier.")

def update_supplier(data):
    sid = input("Supplier ID: ").strip()
    s = next((x for x in data["suppliers"] if str(x["supplier_id"]) == sid), None)
    if not s: print("Supplier not found."); return
    fields = ["supplier_name", "contact_person", "phone", "email", "address"]
    updates = {}
    for f in fields:
        v = input(f"New {f.replace('_',' ')} (Enter keeps current): ").strip()
        if v: updates[f] = v
    if "supplier_name" in updates and any(x is not s and x["supplier_name"].casefold() == updates["supplier_name"].casefold() for x in data["suppliers"]):
        print("Duplicate supplier name."); return
    if updates: update_record(data, "suppliers", "supplier_id", sid, updates); print("Supplier updated.")
    else: print("No changes made.")

def delete_supplier(data):
    sid = input("Supplier ID: ").strip()
    if not any(str(s["supplier_id"]) == sid for s in data["suppliers"]): print("Supplier not found."); return
    linked = any(str(p["supplier_id"]) == sid for p in data["products"] + data["purchases"])
    if linked: print("Cannot delete: supplier is referenced by products or purchases."); return
    data["suppliers"] = [s for s in data["suppliers"] if str(s["supplier_id"]) != sid]
    save_all_data(data); print("Supplier deleted.")

def supplier_menu(data):
    actions = {"1": add_supplier, "2": view_suppliers, "3": search_supplier, "4": update_supplier, "5": delete_supplier}
    while True:
        print("\nSUPPLIER MANAGEMENT\n1 Add\n2 View\n3 Search\n4 Update\n5 Delete\n0 Back")
        ch = input("Choice: ").strip()
        if ch == "0": return
        if ch in actions:
            try: actions[ch](data)
            except (ValueError, KeyError, OSError) as exc: print("Error:", exc)
        else: print("Invalid choice.")

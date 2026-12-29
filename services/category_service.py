from services.data_service import generate_id, save_record, update_record, save_all_data

def add_category(data):
    name = input("Category name: ").strip()
    description = input("Description: ").strip()
    if not name:
        print("Category name is required."); return
    if any(c["category_name"].casefold() == name.casefold() for c in data["categories"]):
        print("Category already exists."); return
    save_record(data, "categories", {
        "category_id": generate_id(data["categories"], "category_id"),
        "category_name": name, "description": description
    })
    print("Category added.")

def view_categories(data):
    if not data["categories"]: print("No categories found."); return
    for c in data["categories"]: print(f'ID {c["category_id"]}: {c["category_name"]} | {c["description"]}')

def search_category(data):
    q = input("Search by ID or name: ").strip().casefold()
    found = [c for c in data["categories"] if str(c["category_id"]) == q or q in c["category_name"].casefold()]
    for c in found: print(c)
    if not found: print("No matching category.")

def update_category(data):
    cid = input("Category ID: ").strip()
    c = next((x for x in data["categories"] if str(x["category_id"]) == cid), None)
    if not c: print("Category not found."); return
    name = input("New name (Enter keeps current): ").strip()
    desc = input("New description (Enter keeps current): ").strip()
    updates = {}
    if name:
        if any(x is not c and x["category_name"].casefold() == name.casefold() for x in data["categories"]):
            print("Duplicate category name."); return
        updates["category_name"] = name
    if desc: updates["description"] = desc
    if updates: update_record(data, "categories", "category_id", cid, updates); print("Category updated.")
    else: print("No changes made.")

def delete_category(data):
    cid = input("Category ID: ").strip()
    if not any(str(c["category_id"]) == cid for c in data["categories"]):
        print("Category not found."); return
    if any(str(p["category_id"]) == cid for p in data["products"]):
        print("Cannot delete: category is used by products."); return
    data["categories"] = [c for c in data["categories"] if str(c["category_id"]) != cid]
    save_all_data(data); print("Category deleted.")

def category_menu(data):
    actions = {"1": add_category, "2": view_categories, "3": search_category, "4": update_category, "5": delete_category}
    while True:
        print("\nCATEGORY MANAGEMENT\n1 Add\n2 View\n3 Search\n4 Update\n5 Delete\n0 Back")
        choice = input("Choice: ").strip()
        if choice == "0": return
        action = actions.get(choice)
        if action:
            try: action(data)
            except (ValueError, KeyError, OSError) as exc: print("Error:", exc)
        else: print("Invalid choice.")

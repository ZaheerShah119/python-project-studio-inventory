from services.data_service import load_all_data, save_all_data
from services.category_service import category_menu
from services.supplier_service import supplier_menu
from services.product_service import product_menu
from services.purchase_service import purchase_menu
from services.sales_service import sales_menu
from services.stock_service import stock_menu
from services.report_service import report_menu

def main():
    data = load_all_data()
    menus = {
        "1": ("Category Management", category_menu),
        "2": ("Supplier Management", supplier_menu),
        "3": ("Product Management", product_menu),
        "4": ("Purchase Management", purchase_menu),
        "5": ("Sales Management", sales_menu),
        "6": ("Stock Management", stock_menu),
        "7": ("Reports, Relationships, Filtering & Sorting", report_menu),
    }
    while True:
        print("\n" + "=" * 55)
        print("       PROJECT STUDIO - INVENTORY MANAGEMENT")
        print("=" * 55)
        for key, (label, _) in menus.items():
            print(f"{key}. {label}")
        print("0. Save and Exit")
        choice = input("Select an option: ").strip()
        if choice == "0":
            save_all_data(data)
            print("All data saved. Goodbye!")
            break
        selected = menus.get(choice)
        if selected:
            try:
                selected[1](data)
            except (ValueError, KeyError, TypeError, OSError) as exc:
                print(f"Operation could not be completed: {exc}")
        else:
            print("Invalid option. Please choose from the menu.")

if __name__ == "__main__":
    main()

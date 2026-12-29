import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
FILES = {
    "categories": "categories.json",
    "suppliers": "suppliers.json",
    "products": "products.json",
    "purchases": "purchases.json",
    "purchase_items": "purchase_items.json",
    "sales": "sales.json",
    "sale_items": "sale_items.json",
    "stock_movements": "stock_movements.json",
}

ID_FIELDS = {
    "categories": "category_id", "suppliers": "supplier_id",
    "products": "product_id", "purchases": "purchase_id",
    "purchase_items": "purchase_item_id", "sales": "sale_id",
    "sale_items": "sale_item_id", "stock_movements": "movement_id",
}

def save_json(path, records):
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(".tmp")
    with temporary.open("w", encoding="utf-8") as handle:
        json.dump(records, handle, indent=4, ensure_ascii=False)
    temporary.replace(path)

def initialize_database():
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    for filename in FILES.values():
        path = DATA_DIR / filename
        if not path.exists():
            save_json(path, [])

def load_json(path):
    if not path.exists():
        save_json(path, [])
    try:
        with path.open("r", encoding="utf-8") as handle:
            records = json.load(handle)
        if not isinstance(records, list):
            raise ValueError(f"{path.name} must contain a JSON list.")
        if not all(isinstance(item, dict) for item in records):
            raise ValueError(f"{path.name} must contain a list of objects.")
        return records
    except json.JSONDecodeError as exc:
        raise ValueError(f"{path.name} is corrupted. Repair the JSON file before continuing.") from exc

def load_all_data():
    initialize_database()
    return {name: load_json(DATA_DIR / filename) for name, filename in FILES.items()}

def save_all_data(data):
    for name, filename in FILES.items():
        if name not in data:
            raise KeyError(f"Missing entity: {name}")
        save_json(DATA_DIR / filename, data[name])

def generate_id(records, id_field):
    numbers = [int(r[id_field]) for r in records if str(r.get(id_field, "")).isdigit()]
    return max(numbers, default=0) + 1

def find_by_id(records, field, value):
    return next((r for r in records if str(r.get(field)) == str(value)), None)

def save_record(data, entity, record):
    if entity not in ID_FIELDS:
        raise KeyError(f"Unknown entity: {entity}")
    id_field = ID_FIELDS[entity]
    if id_field not in record:
        raise ValueError(f"Missing primary key: {id_field}")
    if find_by_id(data[entity], id_field, record[id_field]):
        raise ValueError("Duplicate primary key.")
    data[entity].append(record)
    save_json(DATA_DIR / FILES[entity], data[entity])

def update_record(data, entity, id_field, record_id, updates):
    record = find_by_id(data[entity], id_field, record_id)
    if record is None:
        raise ValueError("Record not found.")
    if id_field in updates and str(updates[id_field]) != str(record_id):
        raise ValueError("Primary key cannot be changed.")
    record.update(updates)
    save_json(DATA_DIR / FILES[entity], data[entity])
    return record

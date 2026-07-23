import json
from pathlib import Path
from models import Item, Menu
def load_menu(filename):
    try:
        with open(filename, 'r') as file:
            data = json.load(file)
    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")
        return None
    except json.JSONDecodeError:
        print(f"Error: The file '{filename}' is not a valid JSON file.")
        return None
    menu = Menu(menu_id=data['menu_id'])
    for item_data in data['items']:
        item = Item(
            item_id=item_data['item_id'],
            name=item_data['name'],
                price=item_data['price'],
                category=item_data['category'],
                promo=item_data.get('promo'),
                instructions=item_data.get('instructions')
            )
        menu.add_item(item)

    return menu

def save_menu(menu,filename):
    data = {"menu_id": menu.menu_id, "items": []}
    for items in menu.items:
        data["items"].append({
            "item_id" : items.item_id,
            "name" : items.name,
            "price" : items.price,
            "category" : items.category,
            "promo" : items.promo,
            "instructions" : items.instructions
        })

    with open(filename, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2, ensure_ascii=False)

def save_sale(sale, filename):
    data = {
        "sale_id": sale.sale_id,
        "orders": [],
        "table": sale.table,
        "paid": sale.paid,
        "payment_method": sale.payment_method,
        "completed_at": (
    sale.completed_at.isoformat(timespec="seconds")
    if sale.completed_at else None
),
    "subtotal": sale.subtotal(),
    "orders": []
}

    for order in sale.orders:
        data["orders"].append({
            "order_id": order.order_id,
            "item": {
                "item_id": order.item.item_id,
                "name": order.item.name,
                "price": order.item.price
            },
            "quantity": order.quantity,
            "discount": order.discount,
            "line_total": order.line_total()
        })
    try:
        with open(filename, "r", encoding="utf-8") as file:
            sales = json.load(file)
    except FileNotFoundError:
        sales = []
    except json.JSONDecodeError:
        sales = []
    sales.append(data)
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(
            sales,
            file,
            indent=2,
            ensure_ascii=False
        )

def save_receipt(sale, directory="receipts"):
    receipt_directory = Path(directory)
    receipt_directory.mkdir(
        parents=True,
        exist_ok=True
    )
    timestamp = sale.completed_at
    filename = (
        receipt_directory
        / f"receipt_{sale.sale_id}_{timestamp}.txt"
    )

    with open(filename, "w", encoding="utf-8") as file:
        file.write(sale.receipt_text())

    return filename
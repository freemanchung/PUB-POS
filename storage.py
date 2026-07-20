import json
from models import Item, Menu

def load_menu(filename):
    try:
        with open(filename, 'r') as f:
            data = json.load(f)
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

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
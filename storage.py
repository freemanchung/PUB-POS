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
                promo=item_data['promo'],
                instructions=item_data['instructions']
            )
        menu.add_item(item)

    return menu
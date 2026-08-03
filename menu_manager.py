from models import Item, Menu, Sale
from storage import save_menu 
def update_price(item: Item, new_price: float, menu: Menu, filename: str):
    item.price = new_price
    save_menu(menu, filename)
    print(f"Updated price of {item.name} to £{new_price:.2f}")
def update_item_name(item: Item, new_name: str):
    item.name = new_name
    save_menu(menu, filename)
    print(f"Updated name of item to {new_name}")
def add_promo(item: Item, promo_text: str, menu: Menu, filename: str):
    item.promo = promo_text
    save_menu(menu, filename)
    print(f"Added promo to {item.name}: {promo_text}")
def remove_promo(item: Item, menu: Menu, filename: str):
    item.promo = None
    save_menu(menu, filename)
    print(f"Removed promo from {item.name}")
def add_item(item: Item, menu: Menu, filename: str):
    menu.add_item(item)
    save_menu(menu, filename)
    print(f"Added item to menu: {item.name}")
def remove_item(menu: Menu, item_id: int, filename: str):
    item = menu.find_item(item_id)
    if item is None:
        print("Item not found.")
        return False
    menu.items.remove(item)
    save_menu(menu, filename)
    print(f"Removed {item.name} from the menu.")
    return True
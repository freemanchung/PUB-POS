# create a menu manager for the pub-pos - with manager mode

from models import Item, Menu, Sale

def update_price(item: Item, new_price: float):
    item.price = new_price
    print(f"Updated price of {item.name} to £{new_price:.2f}")

def update_item_name(item: Item, new_name: str):
    item.name = new_name
    print(f"Updated name of item to {new_name}")

def add_promo(item: Item, promo_text: str):
    item.promo = promo_text
    print(f"Added promo to {item.name}: {promo_text}")

def remove_promo(item: Item):
    item.promo = None
    print(f"Removed promo from {item.name}")

def clear_menu(menu: Menu):
    menu.items.clear()
    print("Cleared all items from the menu.")
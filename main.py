from models import Item, Order, Sale
from storage import load_menu, save_menu, save_sale, save_receipt
from menu_manager import (
    add_item,
    add_promo,
    remove_item,
    remove_promo,
    update_item_name,
    update_price,
)
from database import (
    create_tables, 
    load_menu_from_database
)
from reports import display_report
# load menu
MENU_FILE = "menu.json"
SALES_FILE = "sales.json"
DATABASE_FILE = "pub_pos.db"
create_tables(DATABASE_FILE)
menu = load_menu_from_database(filename = DATABASE_FILE)
current_sale = Sale(1, 1)
# manager mode
def manager_mode():
    while True:
        print("\n--- Manager Mode ---")
        print("1. View Menu")
        print("2. Add Item")
        print("3. Update Price")
        print("4. Update Item Name")
        print("5. Add Promo")
        print("6. Remove Promo")
        print("7. Remove Item")
        print("8. Return to Cashier")
        choice = input("Enter your choice (1-8): ").strip()
        if choice == "1":
                menu.display()
        elif choice == "2":
            manager_add_item()
        elif choice == "3":
            manager_update_price()
        elif choice == "4":
            manager_update_name()
        elif choice == "5":
            manager_add_promo()
        elif choice == "6":
            manager_remove_promo()
        elif choice == "7":
            manager_remove_item()
        elif choice == "8":
            break
        else:
            print("Invalid choice.")
# manager functions
def get_manager_item():
    menu.display()
    try:
        item_id = int(input("\nEnter item ID: "))
    except ValueError:
        print("Item ID must be a whole number.")
        return None
    item = menu.find_item(item_id)
    if item is None:
        print("Item not found.")
    return item
def manager_add_item():
    name = input("Item name: ").strip()
    category = input("Category: ").strip()
    if not name or not category:
        print("Name and category cannot be empty.")
        return
    try:
        price = float(input("Price: £"))
    except ValueError:
        print("Price must be a number.")
        return
    if price < 0:
        print("Price cannot be negative.")
        return
    promo = input("Promo, or leave blank: ").strip()
    instructions = input("Instructions, or leave blank: ").strip()
    item = Item(
        item_id=menu.next_item_id(),
        name=name,
        price=price,
        category=category,
        promo=promo or None,
        instructions=instructions or None
    )
    add_item(menu, item, MENU_FILE)
def manager_update_price():
    item = get_manager_item()
    if item is None:
        return
    try:
        new_price = float(input("New price: £"))
    except ValueError:
        print("Price must be a number.")
        return
    if new_price < 0:
        print("Price cannot be negative.")
        return
    update_price(item, new_price, menu, MENU_FILE)
def manager_update_name():
    item = get_manager_item()
    if item is None:
        return
    new_name = input("New name: ").strip()
    if not new_name:
        print("Name cannot be empty.")
        return
    update_item_name(item, new_name, menu, MENU_FILE)
def manager_add_promo():
    item = get_manager_item()
    if item is None:
        return
    promo_text = input("Promo description: ").strip()
    if not promo_text:
        print("Promo cannot be empty.")
        return
    add_promo(item, promo_text, menu, MENU_FILE)
def manager_remove_promo():
    item = get_manager_item()
    if item is None:
        return
    remove_promo(item, menu, MENU_FILE)
def manager_remove_item():
    item = get_manager_item()
    if item is None:
        return
    confirmation = input(
        f"Remove {item.name}? Enter y to confirm: "
    ).strip().lower()
    if confirmation != "y":
        print("Removal cancelled.")
        return
    remove_item(menu, item.item_id, MENU_FILE)
# add order to sale input
def add_order_to_sale():
    menu.display()
    try:
        item_id = int(input("Enter item ID: "))
        quantity = int(input("Enter quantity: "))
    except ValueError:
        print("Item ID and quantity must be whole numbers.")
        return
    if quantity <= 0:
        print("Quantity must be greater than zero.")
        return
    item = menu.find_item(item_id)
    if item is None:
        print("Item not found.")
        return
    order = Order(
        order_id=current_sale.next_order_id(),
        item=item,
        quantity=quantity
    )
    current_sale.add_order(order)
    print(f"Added {item.name} (x{quantity}) to sale.")
# short goodbye helper
def say_goodbye():
    print("Thank you for visiting! Goodbye!")
# new sale and checkout 
def create_new_sale(previous_sale):
    new_sale_id = previous_sale.sale_id + 1
    return Sale(sale_id=new_sale_id, table=None)
def checkout_current_sale():
    global current_sale
    if not current_sale.orders:
        print("Your sale is empty.")
        return
    current_sale.view_sale()
    print("\nPayment methods:")
    print("1. Cash")
    print("2. Card")
    choice = input("Choose payment method: ").strip()
    if choice == "1":
        payment_method = "cash"
    elif choice == "2":
        payment_method = "card"
    else:
        print("Invalid payment method.")
        return
    try:
        table = int(input("Enter table number: "))
    except ValueError:
        print("Table number must be a whole number.")
        return
    if table<=0:
        print("Table number must be a positive whole number")
        return
    current_sale.table = table
    confirmation = input(
        f"Confirm payment of £{current_sale.subtotal():.2f}? "
        "Enter y to confirm: "
    ).strip().lower()
    if confirmation != "y":
        print("Checkout cancelled.")
        return
    completed = current_sale.complete(payment_method)
    if not completed:
        return
    save_sale(current_sale, SALES_FILE)
    receipt_filename = save_receipt(current_sale)
    print("\n"+current_sale.receipt_text())
    print(f"\nReceipt saved to {receipt_filename}.")
    print("\nPayment successful.")
    print(f"Sale {current_sale.sale_id} has been saved.")
    current_sale = create_new_sale(current_sale)
    print(
        f"New sale {current_sale.sale_id} "
        "has been opened."
    )
def main():
    while True:
        print("1. View Menu")
        print("2. Add Order")
        print("3. Remove Last Order from Sale")
        print("4. View Sale")
        print("5. Checkout")
        print("6. Manager Mode")
        print("7. Reports")
        print("8. Exit")
        choice = input("Enter your choice (1-8): ").strip()
        if choice == '1':
            menu.display()
        elif choice == '2':
            add_order_to_sale()
        elif choice == '3':
            current_sale.remove_last_order()
        elif choice == '4':
            current_sale.view_sale()
        elif choice == '5':
            checkout_current_sale()
        elif choice == '6':
            manager_mode()
        elif choice == '7':
            display_report()
        elif choice == '8':
            say_goodbye()
        else:
            print("Invalid choice. Please try again.")
main()

from models import Item, Menu, Sale, Order
from storage import load_menu
# sample menu
menu = load_menu('menu.json')
current_sale = Sale(1, 1)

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
    order_id = len(current_sale.orders) + 1
    order = Order(order_id, item, quantity)
    current_sale.add_order(order)
    print(f"Added {item.name} (x{quantity}) to sale.")

def say_goodbye():
    print("Thank you for visiting! Goodbye!")

def main():
    while True:
        print("\nWelcome to the Pub! Please select an option:")
        print("1. View Menu")
        print("2. Add Order to Sale")
        print("3. Remove Last Order from Sale")
        print("4. View Sale")
        print("5. Checkout")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")

        if choice == '1':
            menu.display()
        elif choice == '2':
            add_order_to_sale()
        elif choice == '3':
            current_sale.remove_last_order()
        elif choice == '4':
            current_sale.view_sale()
        elif choice == '5':
            current_sale.checkout()
        elif choice == '6':
            say_goodbye()
            return False
        else:
            print("Invalid choice. Please try again.")

main()

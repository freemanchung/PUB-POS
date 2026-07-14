from models import Item, Menu, Sale, Order
# sample menu
sample_menu = Menu(menu_id=1)
sample_menu.add_item(Item(item_id=1, name="Guinness", price=5.55, category="Draught Ales", promo=None))
sample_menu.add_item(Item(item_id=2, name="London Pride", price=4.80, category="Draught Ales", promo=None))
sample_menu.add_item(Item(item_id=3, name="Camden Pale Ale", price=5.50, category="Draught Ales", promo=None))
sample_menu.add_item(Item(item_id=4, name="Mojito", price=8.50, category="Cocktails", promo=None))
sample_menu.add_item(Item(item_id=5, name="Espresso Martini", price=9.00, category="Cocktails", promo=None))
sample_menu.add_item(Item(item_id=6, name="Oldc Fashioned", price=9.50, category="Cocktails", promo=None))
sample_menu.add_item(Item(item_id=7, name="Coke", price=2.80, category="Soft Drinks", promo=None))
sample_menu.add_item(Item(item_id=8, name="Lemonade", price=2.60, category="Soft Drinks", promo=None))
sample_menu.add_item(Item(item_id=9, name="Orange Juice", price=2.90, category="Soft Drinks", promo=None))

current_sale = Sale(1, 1)

def view_menu():
    print("\n--- Drinks Menu ---")
    sample_menu.display()

def add_to_sale():
    # Input and validation
    try:
        item_id = int(input("Enter the id of the drink to add to sale: "))
        quantity = int(input("Enter the quantity: "))
    except ValueError:
        print("Invalid input. Please enter a valid number.")
        return
    if quantity <= 0:
        print("Quantity must be greater than zero.")
        return
    # add item to sale
    item = sample_menu.find_item(item_id)
    if item:
        order = Order(order_id=len(current_sale.orders) + 1, item=item, quantity=quantity)
        current_sale.add_order(order)
        print(f"Added {item.name} (x{quantity}) to sale.")
        order_id = len(current_sale.orders) + 1
    else:
        print(f"Item with ID {item_id} is not on the menu.")
    print(f"Item with ID {item_id} is not on the menu.")

def remove_last_item():
    if current_sale.orders:
        order = current_sale.orders.pop()
        print(f"Removed {order.item.name} (x{order.quantity}) from sale.")
    else:
        print("Your sale is empty.")

def view_sale():
    if not current_sale.orders:
        print("Your sale is empty.")
        return
    print("\n--- Your Sale ---")
    for order in current_sale.orders:
        item = order.item
        print(f"  {item.name} (x{order.quantity}): £{item.price * order.quantity:.2f}")

def checkout():
    if not current_sale.orders:
        print("Your sale is empty.")
        return
    total = sum(item.price for order in current_sale.orders for item in [order.item] * order.quantity)
    print(f"Your total is: £{total:.2f}")

def say_goodbye():
    print("Thank you for visiting! Goodbye!")

def main():
    while True:
        print("\nWelcome to the Pub! Please select an option:")
        print("1. View Menu")
        print("2. Add Item to Sale")
        print("3. Remove Last Item from Sale")
        print("4. View Sale")
        print("5. Checkout")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")

        if choice == '1':
            view_menu()
        elif choice == '2':
            add_to_sale()
        elif choice == '3':
            remove_last_item()
        elif choice == '4':
            view_sale()
        elif choice == '5':
            checkout()
        elif choice == '6':
            say_goodbye()
            return False
        else:
            print("Invalid choice. Please try again.")

main()

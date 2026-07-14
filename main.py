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
            current_sale.view_menu()
        elif choice == '2':
            current_sale.add_to_sale()
        elif choice == '3':
            current_sale.remove_last_item()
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

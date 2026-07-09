# sample menu
menu = {
    "Draught Ales": {
        "Guinness": 5.55,
        "London Pride": 4.80,
        "Camden Pale Ale": 5.50
    },
    "Cocktails": {
        "Mojito": 8.50,
        "Espresso Martini": 9.00,
        "Old Fashioned": 9.50
    },
    "Soft Drinks": {
        "Coke": 2.80,
        "Lemonade": 2.60,
        "Orange Juice": 2.90
    }
}
basket = []

def view_menu():
    print("\n--- Drinks Menu ---")
    for category, items in menu.items():
        print(f"\n{category}:")
        for item, price in items.items():
            print(f"  {item}: ${price:.2f}")

def add_to_basket():
    item = input("Enter the name of the drink to add to basket: ")
    for category, items in menu.items():
        if item in items:
            basket.append(item)
            print(f"Added {item} to basket.")
            return
    print(f"{item} is not on the menu.")

def remove_last_item():
    if basket:
        item = basket.pop()
        print(f"Removed {item} from basket.")
    else:
        print("Your basket is empty.")

def view_basket():
    if not basket:
        print("Your basket is empty.")
        return
    print("\n--- Your Basket ---")
    for item in basket:
        for category, items in menu.items():
            if item in items:
                print(f"  {item}: ${items[item]:.2f}")
                break

def checkout():
    if not basket:
        print("Your basket is empty.")
        return
    total = sum(items[item] for item in basket for category, items in menu.items() if item in items)
    print(f"Your total is: ${total:.2f}")

def exit():
    print("Thank you for visiting! Goodbye!")

def main():
    while True:
        print("\nWelcome to the Pub! Please select an option:")
        print("1. View Menu")
        print("2. Add Item to Basket")
        print("3. Remove Last Item from Basket")
        print("4. View Basket")
        print("5. Checkout")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")

        if choice == '1':
            view_menu()
        elif choice == '2':
            add_to_basket()
        elif choice == '3':
            remove_last_item()
        elif choice == '4':
            view_basket()
        elif choice == '5':
            checkout()
        elif choice == '6':
            exit()
        else:
            print("Invalid choice. Please try again.")

main()

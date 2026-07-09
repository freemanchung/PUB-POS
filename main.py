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
    print("view menu")
def add_to_basket():
    print("add to basket")
def view_basket():
    print("view basket")
def checkout():
    print("checkout")
def exit():
    print("exit")

def main():
    while True:
        print("\nWelcome to the Pub! Please select an option:")
        print("1. View Menu")
        print("2. Add Item to Basket")
        print("3. View Basket")
        print("4. Checkout")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == '1':
            view_menu()
        elif choice == '2':
            add_to_basket()
        elif choice == '3':
            view_basket()
        elif choice == '4':
            checkout()
        elif choice == '5':
            exit()
        else:
            print("Invalid choice. Please try again.")

main()

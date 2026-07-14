# menu contains items, each sale has multiple orders, each order is an item and its quantity

class Menu:
    def __init__(self, menu_id):
        self.menu_id = menu_id
        self.items = []
    def add_item(self, item):
        self.items.append(item)
    def display(self):
        print("\n--- Menu ---")
        for item in self.items:
            item.display()
    def find_item(self, item_id):
        for item in self.items:
            if item.item_id == item_id:
                return item
        return None
class Item:
    def __init__(self, item_id, name, price, category, promo=None, instructions=None):
        self.item_id = item_id
        self.name = name
        self.price = price
        self.category = category
        self.promo = promo 
        self.instructions = instructions
    def display(self):
        promo_text = f" (Promo: {self.promo})" if self.promo else ""
        print(f"{self.name} - £{self.price:.2f}{promo_text}")
        if self.instructions:
            print(f" Instructions: {self.instructions}")
        if self.promo:
            print(f" Promo: {self.promo}")
# sale and basket are interchangable
class Sale:
    def __init__(self,sale_id,table):
        self.sale_id = sale_id
        self.orders = []
        self.table = table
    def add_order(self, order):
        self.orders.append(order)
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

class Order:
    def __init__(self,order_id,item,quantity,discount=None):
        self.order_id = order_id
        self.item = item
        self.quantity = quantity
        self.discount = discount or None
        self.line_total = self.item.price * self.quantity
    
    def display(self):
        print(f"Order ID: {self.order_id}")
        print(f"Item: {self.item.name}")
        print(f"Quantity: {self.quantity}")
        print(f"Price: £{self.item.price:.2f}")
        print(f"Line Total: £{self.line_total:.2f}")
        if self.discount:
            print(f"Discount: {self.discount}") 


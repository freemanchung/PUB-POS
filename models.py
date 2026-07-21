# menu contains items, each sale has multiple orders, each order is an item and its quantity

class Menu:
    def __init__(self, menu_id):
        self.menu_id = menu_id
        self.items = []
    def add_item(self, item):
        self.items.append(item)
    def remove_item(self, item):
        self.items.remove(item)
    def display(self):
        print("\n--- Menu ---")
        for item in self.items:
            item.display()
    def find_item(self, item_id):
        for item in self.items:
            if item.item_id == item_id:
                return item
        return None
    def next_item_id(self):
        if not self.items:
            return 1
        return max(item.item_id for item in self.items) + 1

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
# sale and basket are interchangable
class Sale:
    def __init__(self, sale_id, table=None):
        self.sale_id = sale_id
        self.orders = []
        self.table = table
        self.paid = False

    def add_order(self, order):
        self.orders.append(order)

    def remove_last_order(self):
        if self.orders:
            order = self.orders.pop()
            print(
                f"Removed {order.item.name} "
                f"(x{order.quantity}) from sale."
            )
            return order

        print("Your sale is empty.")
        return None

    def subtotal(self):
        return sum(order.line_total() for order in self.orders)

    def view_sale(self):
        if not self.orders:
            print("Your sale is empty.")
            return

        print("\n--- Your Sale ---")

        for order in self.orders:
            order.display()

        print(f"Subtotal: £{self.subtotal():.2f}")

    def checkout(self):
        if not self.orders:
            print("Your sale is empty.")
            return False

        print(f"Your total is: £{self.subtotal():.2f}")
        self.paid = True
        return True
    
class Order:
    def __init__(self, order_id, item, quantity, discount=None):
        self.order_id = order_id
        self.item = item
        self.quantity = quantity
        self.discount = discount

    def line_total(self):
        return self.item.price * self.quantity
    def display(self):
        print(
            f"{self.order_id}. "
            f"{self.quantity} x {self.item.name} "
            f"= £{self.line_total():.2f}"
        )
        if self.discount:
            print(f"   Discount: {self.discount}")
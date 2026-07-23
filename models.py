# menu contains items, each sale has multiple orders, each order is an item and its quantity
from datetime import datetime
class Menu:
    def __init__(self, menu_id):    
        self.menu_id = menu_id
        self.items = []
        self.payment_method = None
        self.completed_at = None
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
        self.payment_method = None
        self.completed_at = None
    def next_order_id(self):
        if not self.orders:
            return 1
        return max(
            order.order_id
            for order in self.orders
        ) + 1
    def add_order(self, order):
        if self.paid:
            print("This sale has already been completed.")
            return False
        self.orders.append(order)
        return True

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
        if self.table is not None:
            print(f"Table: {self.table}")

        for order in self.orders:
            order.display()

        print(f"Subtotal: £{self.subtotal():.2f}")
        
        if self.paid:
            print(f"Paid by: {self.payment_method}")
            print(f"Completed: {self.completed_at}")


    def checkout(self):
        if not self.orders:
            print("Your sale is empty.")
            return False

        print(f"Your total is: £{self.subtotal():.2f}")
        self.paid = True
        return True
    from datetime import datetime


class Sale:
    def __init__(self, sale_id, table=None):
        self.sale_id = sale_id
        self.orders = []
        self.table = table
        self.paid = False
        self.payment_method = None
        self.completed_at = None

    def add_order(self, order):
        if self.paid:
            print("You cannot add items to a completed sale.")
            return False

        self.orders.append(order)
        return True

    def remove_last_order(self):
        if self.paid:
            print("You cannot change a completed sale.")
            return None

        if not self.orders:
            print("Your sale is empty.")
            return None

        order = self.orders.pop()

        print(
            f"Removed {order.item.name} "
            f"(x{order.quantity}) from sale."
        )

        return order

    def next_order_id(self):
        if not self.orders:
            return 1

        return max(
            order.order_id
            for order in self.orders
        ) + 1

    def subtotal(self):
        return sum(
            order.line_total()
            for order in self.orders
        )

    def view_sale(self):
        if not self.orders:
            print("Your sale is empty.")
            return

        print(f"\n--- Sale {self.sale_id} ---")

        if self.table is not None:
            print(f"Table: {self.table}")

        for order in self.orders:
            order.display()

        print(f"\nSubtotal: £{self.subtotal():.2f}")

        if self.paid:
            print(f"Paid by: {self.payment_method}")
            print(f"Completed: {self.completed_at}")

    def complete(self, payment_method):
        if not self.orders:
            print("Your sale is empty.")
            return False

        if self.paid:
            print("This sale has already been completed.")
            return False

        self.paid = True
        self.payment_method = payment_method
        self.completed_at = datetime.now()

        return True
    # receipts
    def receipt_text(self):
        if not self.paid:
            return "Receipt unavailable: sale has not been completed."

        lines = []

        lines.append("=" * 32)
        lines.append("         THE PYTHON PUB")
        lines.append("=" * 32)
        lines.append(f"Sale ID: {self.sale_id}")

        if self.table is not None:
            lines.append(f"Table: {self.table}")

        lines.append(f"Completed: {self.completed_at}")
        lines.append("-" * 32)

        for order in self.orders:
            lines.append(
                f"{order.quantity} x {order.item.name}"
            )

            lines.append(
                f"  £{order.item.price:.2f} each"
                f"      £{order.line_total():.2f}"
            )

            if order.discount:
                lines.append(
                    f"  Discount: {order.discount}"
                )

        lines.append("-" * 32)
        lines.append(
            f"TOTAL: £{self.subtotal():.2f}"
        )
        lines.append(
            f"PAID BY: {self.payment_method.upper()}"
        )
        lines.append("=" * 32)
        lines.append("       Thank you!")
        lines.append("=" * 32)

        return "\n".join(lines)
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
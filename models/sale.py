from datetime import datetime


class Sale:
    def __init__(
        self,
        sale_id,
        table=None
    ):
        self.sale_id = sale_id
        self.orders = []
        self.table = table
        self.paid = False
        self.payment_method = None
        self.completed_at = None

    def add_order(self, order):
        if self.paid:
            print(
                "You cannot add items "
                "to a completed sale."
            )
            return False

        self.orders.append(order)
        return True

    def remove_last_order(self):
        if self.paid:
            print(
                "You cannot change "
                "a completed sale."
            )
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
            order.total_after_discount()
            for order in self.orders
        )

    def original_subtotal(self):
        return sum(
            order.line_total()
            for order in self.orders
        )

    def total_savings(self):
        return (
            self.original_subtotal()
            - self.subtotal()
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

        if self.total_savings() > 0:
            print(
                f"\nOriginal subtotal: "
                f"£{self.original_subtotal():.2f}"
            )
            print(
                f"Savings: "
                f"£{self.total_savings():.2f}"
            )

        print(
            f"Subtotal: "
            f"£{self.subtotal():.2f}"
        )

        if self.paid:
            print(
                f"Paid by: "
                f"{self.payment_method}"
            )
            print(
                f"Completed: "
                f"{self.completed_at}"
            )

    def complete(self, payment_method):
        if not self.orders:
            print("Your sale is empty.")
            return False

        if self.paid:
            print(
                "This sale has already "
                "been completed."
            )
            return False

        self.paid = True
        self.payment_method = payment_method
        self.completed_at = datetime.now()

        return True

    def receipt_text(self):
        if not self.paid:
            return (
                "Receipt unavailable: "
                "sale has not been completed."
            )

        lines = []

        lines.append("=" * 32)
        lines.append(
            "THE PYTHON PUB".center(32)
        )
        lines.append("=" * 32)
        lines.append(
            f"Sale ID: {self.sale_id}"
        )

        if self.table is not None:
            lines.append(
                f"Table: {self.table}"
            )

        lines.append(
            f"Completed: {self.completed_at}"
        )
        lines.append("-" * 32)

        for order in self.orders:
            lines.append(
                f"{order.quantity} x "
                f"{order.item.name}"
            )

            lines.append(
                f"  £{order.item.price:.2f} each"
            )

            if order.savings() > 0:
                lines.append(
                    f"  Original: "
                    f"£{order.line_total():.2f}"
                )
                lines.append(
                    f"  Promo: "
                    f"{order.item.promo}"
                )
                lines.append(
                    f"  Line total: "
                    f"£{order.total_after_discount():.2f}"
                )
            else:
                lines.append(
                    f"  Line total: "
                    f"£{order.line_total():.2f}"
                )

            if order.discount:
                lines.append(
                    f"  Discount: "
                    f"{order.discount}"
                )

        lines.append("-" * 32)

        if self.total_savings() > 0:
            lines.append(
                f"SAVINGS: "
                f"£{self.total_savings():.2f}"
            )

        lines.append(
            f"TOTAL: £{self.subtotal():.2f}"
        )
        lines.append(
            f"PAID BY: "
            f"{self.payment_method.upper()}"
        )
        lines.append("=" * 32)
        lines.append(
            "Thank you!".center(32)
        )
        lines.append("=" * 32)

        return "\n".join(lines)
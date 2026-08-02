class Order:
    def __init__(
        self,
        order_id,
        item,
        quantity,
        discount=None
    ):
        self.order_id = order_id
        self.item = item
        self.quantity = quantity
        self.discount = discount

    def line_total(self):
        return self.item.price * self.quantity

    def total_after_discount(self):
        if self.item.promo == "2 for £13":
            pairs = self.quantity // 2
            leftover = self.quantity % 2

            return (
                pairs * 13
                + leftover * self.item.price
            )

        return self.line_total()

    def savings(self):
        return (
            self.line_total()
            - self.total_after_discount()
        )

    def display(self):
        print(
            f"{self.order_id}. "
            f"{self.quantity} x "
            f"{self.item.name}"
        )

        if self.savings() > 0:
            print(
                f"   Original: "
                f"£{self.line_total():.2f}"
            )
            print(
                f"   Promo total: "
                f"£{self.total_after_discount():.2f}"
            )
            print(
                f"   Saving: "
                f"£{self.savings():.2f}"
            )
        else:
            print(
                f"   Total: "
                f"£{self.line_total():.2f}"
            )

        if self.discount:
            print(
                f"   Discount: {self.discount}"
            )
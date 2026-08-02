class Item:
    def __init__(
        self,
        item_id,
        name,
        price,
        category,
        promo=None,
        instructions=None
    ):
        self.item_id = item_id
        self.name = name
        self.price = price
        self.category = category
        self.promo = promo
        self.instructions = instructions

    def display(self):
        promo_text = (
            f" (Promo: {self.promo})"
            if self.promo
            else ""
        )

        print(
            f"{self.item_id}. "
            f"{self.name} - £{self.price:.2f}"
            f"{promo_text}"
        )

        if self.instructions:
            print(
                f"   Instructions: "
                f"{self.instructions}"
            )
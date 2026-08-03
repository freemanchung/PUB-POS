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
        print(f"\n")

    def find_item(self, item_id):
        for item in self.items:
            if item.item_id == item_id:
                return item

        return None

    def next_item_id(self):
        if not self.items:
            return 1

        return max(
            item.item_id
            for item in self.items
        ) + 1
from menu_manager import remove_item, update_price
from models import Item, Menu
from storage import load_menu


def test_update_price_saves_change(tmp_path):
    menu = Menu(menu_id=1)
    item = Item(1, "Guinness", 5.50, "Draught")
    menu.add_item(item)

    filename = tmp_path / "menu.json"

    update_price(item, 6.00, menu, filename)

    loaded_menu = load_menu(filename)

    assert loaded_menu.items[0].price == 6.00


def test_remove_item_saves_change(tmp_path):
    menu = Menu(menu_id=1)
    menu.add_item(Item(1, "Guinness", 5.50, "Draught"))
    menu.add_item(Item(2, "Coke", 2.80, "Soft Drinks"))

    filename = tmp_path / "menu.json"

    result = remove_item(menu, 1, filename)
    loaded_menu = load_menu(filename)

    assert result is True
    assert len(loaded_menu.items) == 1
    assert loaded_menu.items[0].name == "Coke"
from database import (
    create_tables,
    load_menu_from_database,
    save_item,
    save_menu_to_database
)
from models import Item, Menu


def test_create_database_tables(tmp_path):
    database_file = tmp_path / "test.db"

    create_tables(database_file)

    assert database_file.exists()


def test_save_and_load_item(tmp_path):
    database_file = tmp_path / "test.db"
    create_tables(database_file)

    item = Item(
        item_id=1,
        name="Guinness",
        price=5.55,
        category="Draught Ales"
    )

    save_item(item, database_file)

    menu = load_menu_from_database(
        filename=database_file
    )

    assert len(menu.items) == 1
    assert menu.items[0].name == "Guinness"
    assert menu.items[0].price == 5.55


def test_save_complete_menu(tmp_path):
    database_file = tmp_path / "test.db"
    create_tables(database_file)

    menu = Menu(menu_id=1)

    menu.add_item(
        Item(
            item_id=1,
            name="Guinness",
            price=5.55,
            category="Draught Ales"
        )
    )

    menu.add_item(
        Item(
            item_id=2,
            name="Mojito",
            price=8.50,
            category="Cocktails",
            promo="2 for £13"
        )
    )

    save_menu_to_database(
        menu,
        database_file
    )

    loaded_menu = load_menu_from_database(
        filename=database_file
    )

    assert len(loaded_menu.items) == 2
    assert loaded_menu.items[1].name == "Mojito"
    assert loaded_menu.items[1].promo == "2 for £13"


def test_saving_existing_item_updates_it(tmp_path):
    database_file = tmp_path / "test.db"
    create_tables(database_file)

    item = Item(
        item_id=1,
        name="Guinness",
        price=5.55,
        category="Draught Ales"
    )

    save_item(item, database_file)

    item.price = 6.00

    save_item(item, database_file)

    menu = load_menu_from_database(
        filename=database_file
    )

    assert len(menu.items) == 1
    assert menu.items[0].price == 6.00
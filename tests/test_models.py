from models import Item, Menu, Order, Sale


def test_menu_can_find_item_by_id():
    menu = Menu(menu_id=1)

    mojito = Item(
        item_id=1,
        name="Mojito",
        price=8.50,
        category="Cocktails"
    )

    menu.add_item(mojito)

    assert menu.find_item(1) is mojito
    assert menu.find_item(999) is None


def test_order_calculates_line_total():
    guinness = Item(
        item_id=1,
        name="Guinness",
        price=5.55,
        category="Draught Ales"
    )

    order = Order(
        order_id=1,
        item=guinness,
        quantity=2
    )

    assert order.line_total() == 11.10


def test_sale_calculates_subtotal():
    sale = Sale(sale_id=1, table=4)

    guinness = Item(
        item_id=1,
        name="Guinness",
        price=5.55,
        category="Draught Ales"
    )

    mojito = Item(
        item_id=2,
        name="Mojito",
        price=8.50,
        category="Cocktails"
    )

    sale.add_order(Order(1, guinness, 2))
    sale.add_order(Order(2, mojito, 1))

    assert sale.subtotal() == 19.60


def test_empty_sale_cannot_be_checked_out():
    sale = Sale(sale_id=1)

    result = sale.checkout()

    assert result is False
    assert sale.paid is False


def test_sale_can_be_checked_out():
    sale = Sale(sale_id=1)

    coke = Item(
        item_id=1,
        name="Coke",
        price=2.80,
        category="Soft Drinks"
    )

    sale.add_order(Order(1, coke, 1))

    result = sale.checkout()

    assert result is True
    assert sale.paid is True
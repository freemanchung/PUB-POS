import json

from models import Item, Order, Sale
from storage import save_sale


def test_sale_can_be_completed():
    item = Item(
        item_id=1,
        name="Guinness",
        price=5.95,
        category="Draught"
    )

    order = Order(
        order_id=1,
        item=item,
        quantity=2
    )

    sale = Sale(
        sale_id=1,
        table=4
    )

    sale.add_order(order)

    result = sale.complete("card")

    assert result is True
    assert sale.paid is True
    assert sale.payment_method == "card"
    assert sale.completed_at is not None


def test_empty_sale_cannot_be_completed():
    sale = Sale(
        sale_id=1,
        table=4
    )

    result = sale.complete("cash")

    assert result is False
    assert sale.paid is False


def test_completed_sale_cannot_accept_orders():
    sale = Sale(
        sale_id=1,
        table=4
    )

    item = Item(
        item_id=1,
        name="Coke",
        price=2.80,
        category="Soft Drinks"
    )

    first_order = Order(
        order_id=1,
        item=item,
        quantity=1
    )

    sale.add_order(first_order)
    sale.complete("cash")

    second_order = Order(
        order_id=2,
        item=item,
        quantity=1
    )

    result = sale.add_order(second_order)

    assert result is False
    assert len(sale.orders) == 1


def test_save_completed_sale(tmp_path):
    item = Item(
        item_id=1,
        name="Guinness",
        price=5.95,
        category="Draught"
    )

    sale = Sale(
        sale_id=3,
        table=8
    )

    sale.add_order(
        Order(
            order_id=1,
            item=item,
            quantity=2
        )
    )

    sale.complete("card")

    filename = tmp_path / "sales.json"

    save_sale(sale, filename)

    with open(filename, "r", encoding="utf-8") as file:
        sales = json.load(file)
    print(sales)
    assert len(sales) == 1
    assert sales[0]["sale_id"] == 3
    assert sales[0]["payment_method"] == "card"
    assert sales[0]["subtotal"] == 11.90
    assert sales[0]["orders"][0]["quantity"] == 2
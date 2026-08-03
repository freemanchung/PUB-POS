from database import (
    create_tables,
    save_item,
    save_sale_to_database
)
from models import Item, Order, Sale
from reports import (
    get_popular_items,
    get_revenue_by_payment_method,
    get_total_revenue,
    get_total_sales
)


def create_test_sale(
    database_file,
    sale_id,
    item,
    quantity,
    payment_method
):
    save_item(item, database_file)

    sale = Sale(
        sale_id=sale_id,
        table=1
    )

    sale.add_order(
        Order(
            order_id=1,
            item=item,
            quantity=quantity
        )
    )

    sale.complete(payment_method)

    save_sale_to_database(
        sale,
        database_file
    )


def test_empty_database_report(tmp_path):
    database_file = tmp_path / "test.db"
    create_tables(database_file)

    assert get_total_sales(database_file) == 0
    assert get_total_revenue(database_file) == 0
    assert get_popular_items(database_file) == []


def test_total_sales_and_revenue(tmp_path):
    database_file = tmp_path / "test.db"
    create_tables(database_file)

    guinness = Item(
        item_id=1,
        name="Guinness",
        price=5.50,
        category="Draught"
    )

    create_test_sale(
        database_file=database_file,
        sale_id=1,
        item=guinness,
        quantity=2,
        payment_method="card"
    )

    assert get_total_sales(database_file) == 1
    assert get_total_revenue(database_file) == 11.00


def test_popular_items(tmp_path):
    database_file = tmp_path / "test.db"
    create_tables(database_file)

    guinness = Item(
        item_id=1,
        name="Guinness",
        price=5.50,
        category="Draught"
    )

    coke = Item(
        item_id=2,
        name="Coke",
        price=2.80,
        category="Soft Drinks"
    )

    create_test_sale(
        database_file,
        1,
        guinness,
        5,
        "card"
    )

    create_test_sale(
        database_file,
        2,
        coke,
        2,
        "cash"
    )

    rows = get_popular_items(database_file)

    assert rows[0]["name"] == "Guinness"
    assert rows[0]["total_quantity"] == 5
    assert rows[1]["name"] == "Coke"


def test_revenue_by_payment_method(tmp_path):
    database_file = tmp_path / "test.db"
    create_tables(database_file)

    guinness = Item(
        item_id=1,
        name="Guinness",
        price=5.00,
        category="Draught"
    )

    create_test_sale(
        database_file,
        1,
        guinness,
        2,
        "card"
    )

    create_test_sale(
        database_file,
        2,
        guinness,
        1,
        "cash"
    )

    rows = get_revenue_by_payment_method(
        database_file
    )

    result = {
        row["payment_method"]: row["revenue"]
        for row in rows
    }

    assert result["card"] == 10.00
    assert result["cash"] == 5.00

def test_revenue_uses_promotional_price(tmp_path):
    database_file = tmp_path / "test.db"
    create_tables(database_file)

    mojito = Item(
        item_id=1,
        name="Mojito",
        price=8.50,
        category="Cocktails",
        promo="2 for £13"
    )

    create_test_sale(
        database_file=database_file,
        sale_id=1,
        item=mojito,
        quantity=2,
        payment_method="card"
    )

    assert get_total_revenue(database_file) == 13.00\
    
def test_sale_keeps_original_price_after_menu_change(tmp_path):
    database_file = tmp_path / "test.db"
    create_tables(database_file)

    guinness = Item(
        item_id=1,
        name="Guinness",
        price=5.50,
        category="Draught"
    )

    create_test_sale(
        database_file,
        1,
        guinness,
        2,
        "card"
    )

    guinness.price = 7.00
    save_item(guinness, database_file)

    assert get_total_revenue(database_file) == 11.00
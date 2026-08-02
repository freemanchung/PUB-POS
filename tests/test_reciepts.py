from models import Item, Order, Sale
from storage import save_receipt


def create_completed_sale():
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
        sale_id=10,
        table=4
    )

    sale.add_order(order)
    sale.complete("card")

    return sale


def test_receipt_contains_sale_details():
    sale = create_completed_sale()

    receipt = sale.receipt_text()

    assert "Sale ID: 10" in receipt
    assert "Table: 4" in receipt
    assert "2 x Guinness" in receipt
    assert "£11.90" in receipt
    assert "PAID BY: CARD" in receipt


def test_unpaid_sale_has_no_receipt():
    sale = Sale(
        sale_id=1,
        table=2
    )

    receipt = sale.receipt_text()

    assert (
        receipt
        == "Receipt unavailable: "
        "sale has not been completed."
    )


def test_receipt_is_saved_to_file(tmp_path):
    sale = create_completed_sale()

    filename = save_receipt(
        sale,
        directory=tmp_path
    )

    assert filename.exists()

    receipt_contents = filename.read_text(
        encoding="utf-8"
    )

    assert "THE PYTHON PUB" in receipt_contents
    assert "Guinness" in receipt_contents
    assert "£11.90" in receipt_contents
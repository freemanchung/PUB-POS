import sqlite3

from models import Item, Menu


def connect_database(filename="pub_pos.db"):
    connection = sqlite3.connect(filename)
    connection.row_factory = sqlite3.Row
    connection.execute(
        "PRAGMA foreign_keys = ON"
    )
    return connection
def create_tables(filename="pub_pos.db"):
    connection = connect_database(filename)

    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS items (
            item_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            price REAL NOT NULL CHECK (price >= 0),
            category TEXT NOT NULL,
            promo TEXT,
            instructions TEXT
        )
        """
    )

    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS sales (
            sale_id INTEGER PRIMARY KEY,
            table_number INTEGER,
            payment_method TEXT,
            completed_at TEXT
        )
        """
    )

    connection.execute(
    """
    CREATE TABLE IF NOT EXISTS sale_orders (
        sale_order_id INTEGER PRIMARY KEY AUTOINCREMENT,
        order_id INTEGER NOT NULL,
        sale_id INTEGER NOT NULL,
        item_id INTEGER NOT NULL,
        quantity INTEGER NOT NULL CHECK (quantity > 0),
        unit_price REAL NOT NULL CHECK (unit_price >= 0),
        line_total REAL NOT NULL CHECK (line_total >= 0),
        discount TEXT,

        FOREIGN KEY (sale_id)
            REFERENCES sales(sale_id),

        FOREIGN KEY (item_id)
            REFERENCES items(item_id)
    )
    """
)

    connection.commit()
    connection.close()
def save_item(item, filename="pub_pos.db"):
    connection = connect_database(filename)
    connection.execute(
        """
        INSERT INTO items (
            item_id,
            name,
            price,
            category,
            promo,
            instructions
        )
        VALUES (?, ?, ?, ?, ?, ?)
        ON CONFLICT(item_id) DO UPDATE SET
            name = excluded.name,
            price = excluded.price,
            category = excluded.category,
            promo = excluded.promo,
            instructions = excluded.instructions
        """,
        (
            item.item_id,
            item.name,
            item.price,
            item.category,
            item.promo,
            item.instructions
        )
    )
    connection.commit()
    connection.close()
def save_menu_to_database(
    menu,
    filename="pub_pos.db"
):
    connection = connect_database(filename)
    for item in menu.items:
        connection.execute(
            """
            INSERT INTO items (
                item_id,
                name,
                price,
                category,
                promo,
                instructions
            )
            VALUES (?, ?, ?, ?, ?, ?)
            ON CONFLICT(item_id) DO UPDATE SET
                name = excluded.name,
                price = excluded.price,
                category = excluded.category,
                promo = excluded.promo,
                instructions = excluded.instructions
            """,
            (
                item.item_id,
                item.name,
                item.price,
                item.category,
                item.promo,
                item.instructions
            )
        )
    connection.commit()
    connection.close()
def load_menu_from_database(
    menu_id=1,
    filename="pub_pos.db"
):
    connection = connect_database(filename)
    rows = connection.execute(
        """
        SELECT
            item_id,
            name,
            price,
            category,
            promo,
            instructions
        FROM items
        ORDER BY item_id
        """
    ).fetchall()
    connection.close()
    menu = Menu(menu_id=menu_id)
    for row in rows:
        item = Item(
            item_id=row["item_id"],
            name=row["name"],
            price=row["price"],
            category=row["category"],
            promo=row["promo"],
            instructions=row["instructions"]
        )
        menu.add_item(item)
    return menu
def save_sale_to_database(
    sale,
    filename="pub_pos.db"
):
    if not sale.paid:
        raise ValueError(
            "Only completed sales can be saved."
        )

    connection = connect_database(filename)

    try:
        connection.execute(
            """
            INSERT INTO sales (
                sale_id,
                table_number,
                payment_method,
                completed_at
            )
            VALUES (?, ?, ?, ?)
            """,
            (
                sale.sale_id,
                sale.table,
                sale.payment_method,
                str(sale.completed_at)
            )
        )

        for order in sale.orders:
            connection.execute(
                """
                INSERT INTO sale_orders (
                    order_id,
                    sale_id,
                    item_id,
                    quantity,
                    unit_price,
                    line_total,
                    discount
                )
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    order.order_id,
                    sale.sale_id,
                    order.item.item_id,
                    order.quantity,
                    order.item.price,
                    order.total_after_discount(),
                    order.discount
                )
            )
        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()

def delete_item(
    item_id,
    filename="pub_pos.db"
):
    connection = connect_database(filename)

    try:
        connection.execute(
            """
            DELETE FROM items
            WHERE item_id = ?
            """,
            (item_id,)
        )

        connection.commit()

    finally:
        connection.close()

def next_sale_id(filename="pub_pos.db"):
    connection = connect_database(filename)

    row = connection.execute(
        """
        SELECT COALESCE(MAX(sale_id), 0) + 1
            AS next_id
        FROM sales
        """
    ).fetchone()

    connection.close()

    return row["next_id"]
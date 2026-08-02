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
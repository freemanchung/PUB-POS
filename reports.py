from database import connect_database

def get_total_sales(filename="pub_pos.db"):
    connection = connect_database(filename)
    row = connection.execute(
        """
        SELECT COUNT(*) AS total_sales
        FROM sales
        """
    ).fetchone()
    connection.close()
    return row["total_sales"]

def get_total_revenue(filename="pub_pos.db"):
    connection = connect_database(filename)
    row = connection.execute(
        """
        SELECT COALESCE(
            SUM(sale_orders.quantity * items.price), 
            0
            ) AS total_revenue
            FROM sale_orders
            JOIN items 
            ON sale_orders.item_id = items.item_id
        """
    ).fetchone()
    connection.close()
    return row["total_revenue"]

def get_popular_items(
        filename="pub_pos.db",
        limit=5
):
    connection = connect_database(filename)
    rows = connection.execute(
        """
        SELECT
            items.name,
            SUM(sale_orders.quantity) AS total_quantity
        FROM sale_orders
        JOIN items
            ON sale_orders.item_id = items.item_id
        GROUP BY
            items.item_id,
            items.name
        ORDER BY total_quantity DESC
        LIMIT ?
        """,
        (limit,)
    ).fetchall()
    connection.close()
    return rows

def get_revenue_by_payment_method(
    filename="pub_pos.db"
):
    connection = connect_database(filename)

    rows = connection.execute(
        """
        SELECT
            sales.payment_method,
            COALESCE(
                SUM(
                    sale_orders.quantity
                    * items.price
                ),
                0
            ) AS revenue
        FROM sales
        JOIN sale_orders
            ON sales.sale_id = sale_orders.sale_id
        JOIN items
            ON sale_orders.item_id = items.item_id
        GROUP BY sales.payment_method
        ORDER BY revenue DESC
        """
    ).fetchall()

    connection.close()

    return rows

def display_report(filename="pub_pos.db"):
    total_sales = get_total_sales(filename)
    total_revenue = get_total_revenue(filename)
    popular_items = get_popular_items(filename)
    payment_revenue = get_revenue_by_payment_method(filename)

    print("\n--- Sales Report ---")
    print(f"Completed sales: {total_sales}")
    print(f"Total revenue: £{total_revenue:.2f}")

    print("\nBest-selling items:")

    if not popular_items:
        print("No item sales recorded.")
    else:
        for position, row in enumerate(
            popular_items,
            start=1
        ):
            print(
                f"{position}. "
                f"{row['name']} - "
                f"{row['total_quantity']} sold"
            )

    print("\nRevenue by payment method:")

    if not payment_revenue:
        print("No payments recorded.")
    else:
        for row in payment_revenue:
            method = (
                row["payment_method"]
                or "Unknown"
            )

            print(
                f"{method.title()}: "
                f"£{row['revenue']:.2f}"
            )

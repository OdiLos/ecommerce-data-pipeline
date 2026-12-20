import pandas as pd

def validate_fact_references(connection):
    """
    Validates source records (orders, customers, products) before fact-table insertion
    
    Parameters:
        connection: Database connection object.

    """
    missing_records = pd.read_sql_query("""
        SELECT o.order_id
        FROM orders AS o
        LEFT JOIN customers AS c
            ON o.customer_id = c.customer_id
        LEFT JOIN products AS p
            ON o.product = p.product
        WHERE c.customer_id IS NULL
            OR p.product_id IS NULL;
        """, connection)

    if not missing_records.empty:
        raise ValueError(
            f"Fact table validation failed: "
            f"{len(missing_records)} orders have missing references"
        )

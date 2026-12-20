import logging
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

def validate_star_schema_references(connection):
    """
    Validates fact table records against dimension tables for referential integrity.
    
    Parameters:
        connection: Database connection object.

    """
    integrity_issues = pd.read_sql_query("""
        SELECT fo.order_id
        FROM fact_orders AS fo
        LEFT JOIN dim_customers AS dc
            ON fo.customer_id = dc.customer_id
        LEFT JOIN dim_products AS dp
            ON fo.product_id = dp.product_id
        WHERE dc.customer_id IS NULL
            OR dp.product_id IS NULL;
        """, connection)

    if not integrity_issues.empty:
        raise ValueError(
            f"Referential integrity validation FAILED: "
            f"{len(integrity_issues)} unmatched records found in fact_orders."
        )
    else:
        logging.info("Referential integrity validation: PASSED")

        
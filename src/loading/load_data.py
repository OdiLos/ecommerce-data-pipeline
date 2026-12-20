from sqlalchemy import text
import logging
from transformation.transform_data import validate_fact_references
from validation.validation_functions import validate_record_count


def load_data(connect, valid_orders, invalid_orders, 
              valid_customers, invalid_customers, 
              valid_products, invalid_products):
    """
    Loads validated data into the database.

    Parameters:
        connect: Database connection object.
        valid_orders: DataFrame containing valid orders.
        invalid_orders: DataFrame containing rejected orders.
        valid_customers: DataFrame containing valid customers.
        invalid_customers: DataFrame containing rejected customers.
        valid_products: DataFrame containing valid products.
        invalid_products: DataFrame containing rejected products.

    """
    try:
        # Load valid data into the database
        valid_orders.to_sql('orders', connect, if_exists='replace', index=False)
        valid_customers.to_sql('customers', connect, if_exists='replace', index=False)
        valid_products.to_sql('products', connect, if_exists='replace', index=False)

        # Load invalid data into the database
        invalid_orders.to_sql('rejected_orders', connect, if_exists='replace', index=False)
        invalid_customers.to_sql('rejected_customers', connect, if_exists='replace', index=False)
        invalid_products.to_sql('rejected_products', connect, if_exists='replace', index=False)

        # Validate fact references after loading data
        validate_fact_references(connect)

        # Building Star Schema
        # Create dimensional tables
        connect.execute(text("DROP TABLE IF EXISTS dim_customers"))
        connect.execute(text("DROP TABLE IF EXISTS dim_products"))

        connect.execute(text("""
        CREATE TABLE dim_customers (
            customer_id TEXT PRIMARY KEY,
            name TEXT,
            city TEXT,
            email TEXT
        );
        """))
        
        connect.execute(text("""
        INSERT INTO dim_customers
        SELECT customer_id, name, city, email
        FROM customers;
        """))
        
        connect.execute(text("""
        CREATE TABLE dim_products (
            product_id TEXT PRIMARY KEY,
            product TEXT,
            category TEXT);
        """))
        
        connect.execute(text("""
        INSERT INTO dim_products
        SELECT product_id, product, category
        FROM products;
        """))
        
        # Create fact table
        connect.execute(text("DROP TABLE IF EXISTS fact_orders"))
        
        connect.execute(text("""
        CREATE TABLE fact_orders (
            order_id TEXT PRIMARY KEY,
            customer_id TEXT,
            product_id TEXT,
            quantity INTEGER,
            revenue REAL,
            payment_status TEXT
        );
        """))

        # logging.info(f"Orders before INSERT: {connect.execute(text('SELECT COUNT(*) FROM orders')).scalar_one()}")
        # logging.info(f"Customers before INSERT: {connect.execute(text('SELECT COUNT(*) FROM customers')).scalar_one()}")
        # logging.info(f"Products before INSERT: {connect.execute(text('SELECT COUNT(*) FROM products')).scalar_one()}")

        connect.execute(text("""
        INSERT INTO fact_orders
        SELECT 
            o.order_id, 
            c.customer_id, 
            p.product_id, 
            o.quantity, 
            o.price * o.quantity AS revenue, 
            o.payment_status
        FROM orders AS o
        JOIN customers AS c
            ON o.customer_id = c.customer_id
        JOIN products AS p
            ON o.product = p.product
        """))

        # logging.info(f"Fact orders after INSERT: {connect.execute(text('SELECT COUNT(*) FROM fact_orders')).scalar_one()}")

        # Validity check for data integrity
        validate_record_count(connect, "orders", len(valid_orders))
        validate_record_count(connect,"rejected_orders", len(invalid_orders))
        validate_record_count(connect,"customers", len(valid_customers))
        validate_record_count(connect,"rejected_customers", len(invalid_customers))
        validate_record_count(connect,"products", len(valid_products))
        validate_record_count(connect,"rejected_products", len(invalid_products))
        validate_record_count(connect,"dim_customers", len(valid_customers))
        validate_record_count(connect,"dim_products", len(valid_products))
        validate_record_count(connect,"fact_orders", len(valid_orders))

    except Exception as e:
        raise RuntimeError(f"Database loading failed: {e}") from e

    logging.info("Data successfully loaded and star schema created in warehouse.db")


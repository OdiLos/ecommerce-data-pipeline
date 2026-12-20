from pathlib import Path
import logging
import time
from sqlalchemy import create_engine, event
from extraction.extraction_functions import extract_data
from loading.load_data import load_data
from transformation.transform_data import validate_star_schema_references
from validation.validation_functions import (
    validate_data_set, 
    validate_orders, 
    remove_exact_duplicates
)

# E-commerce ETL pipeline
# Data quality validation and reporting

# Initiate pipeline timer
pipeline_start = time.perf_counter()

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Locate project directory
project_root = Path(__file__).resolve().parent.parent

# Define the path to the data warehouse database
database_file = project_root / "database" / "warehouse.db"

# Create a SQLAlchemy engine to manage database connections and transactions
engine = create_engine(f"sqlite:///{database_file}")
# Configure SQLite to use explicit transaction control
@event.listens_for(engine, "connect")
def configure_sqlite(dbapi_connection, connection_record):
    dbapi_connection.isolation_level = None


@event.listens_for(engine, "begin")
def begin_transaction(connection):
    connection.exec_driver_sql("BEGIN")

# Define the path to raw CSV files
orders_file = project_root / "data" / "raw" / "orders.csv"
customers_file = project_root / "data" / "raw" / "customers.csv"
products_file = project_root / "data" / "raw" / "products.csv"

# Extract and validate orders dataset
required_order_fields = [
        "order_id", "customer_id", "product",
        "price", "quantity", "payment_status"
    ]
orders_df = extract_data(orders_file, required_order_fields)

# Extract and validate customers dataset
required_customer_fields = ["customer_id", "name", "city", "email"]
customers_df = extract_data(customers_file, required_customer_fields)

# Extract and validate products dataset
required_product_fields = ['product_id', 'product', 'category']
products_df = extract_data(products_file, required_product_fields)


# Inspect Orders data quality
logging.debug(f"Missing values: {orders_df.isnull().sum()}")
logging.debug(f"Duplicate order records: {orders_df.duplicated().sum()}")
logging.debug(f"Invalid quantities: {(orders_df['quantity']<=0).sum()}")


# Remove exact duplicate records from orders
original_count = len(orders_df)

t_orders, duplicate_orders = remove_exact_duplicates(orders_df)

total_orders = len(t_orders)
# Check that orders are available for processing
if total_orders == 0:
    logging.error("No orders available for processing.")
    raise ValueError("Orders dataset is empty after deduplication.")


valid_orders, invalid_orders = validate_orders(t_orders, required_order_fields, 'order_id')

valid_order_count = len(valid_orders)
invalid_order_count = len(invalid_orders)

logging.info(f"Valid Orders: {valid_order_count}")
logging.info(f"Rejected orders: {invalid_order_count}")

if invalid_order_count > 0:
    logging.warning(f"{invalid_order_count} orders were rejected.")



valid_percentage = (valid_order_count / total_orders) * 100
invalid_percentage = (invalid_order_count / total_orders) * 100

logging.info(f"Total orders processed: {total_orders}")
logging.info(f"Valid data percentage: {valid_percentage:.2f}%")
logging.info(f"Invalid data percentage: {invalid_percentage:.2f}%")

MAX_INVALID_PERCENTAGE = 30

if invalid_percentage > MAX_INVALID_PERCENTAGE:
    logging.error(
        f"Invalid data percentage ({invalid_percentage:.2f}%)"
        f"exceeds threshold ({MAX_INVALID_PERCENTAGE}%)"
    )
    raise ValueError("Data quality threshold exceeded.")

logging.info(f"Data quality threshold passed: "
             f"{invalid_percentage:.2f}% invalid "
             f"(maximum allowed: {MAX_INVALID_PERCENTAGE:.2f}%)")

# Inspect Customer data quality

logging.debug(f"Duplicate customer IDs: {customers_df['customer_id'].duplicated().sum()}")

valid_customers, invalid_customers = validate_data_set(customers_df, required_customer_fields, "customer_id")

valid_customer_count = len(valid_customers)
invalid_customer_count = len(invalid_customers)
logging.info(invalid_customers)
logging.info(
    f"Customers validated: {valid_customer_count} valid, {invalid_customer_count} rejected"
)

# Inspect Product data quality

logging.debug(f"Duplicate product IDs: {products_df['product_id'].duplicated().sum()}")

valid_products, invalid_products = validate_data_set(products_df, required_product_fields, "product_id")

valid_product_count = len(valid_products)
invalid_product_count = len(invalid_products)

logging.info(
    f"Products validated: {valid_product_count} valid, {invalid_product_count} rejected"
)

# Load data and Build Star Schema
with engine.begin() as connection:
    load_data(
        connection,
        valid_orders,
        invalid_orders,
        valid_customers,
        invalid_customers,
        valid_products,
        invalid_products
    )

    # Verify the loaded data
    validate_star_schema_references(connection)



logging.info("========== PIPELINE SUMMARY ==========")
logging.info(f"Original orders extracted: {original_count}")
logging.info(f"Exact duplicates removed: {len(duplicate_orders)}")
logging.info(f"Orders processed: {total_orders}")
logging.info(f"Valid orders: {valid_order_count}")
logging.info(f"Rejected orders: {invalid_order_count}")
logging.info(f"Customers loaded: {valid_customer_count}")
logging.info(f"Products loaded: {valid_product_count}")

# End pipeline timer
pipeline_end = time.perf_counter()

# Calculate pipeline duration
execution_time = pipeline_end - pipeline_start

logging.info(
    f"Pipeline execution time: {execution_time:.2f} seconds"
)

# Dispose of SQLAlchemy engine and release pooled connections
engine.dispose()
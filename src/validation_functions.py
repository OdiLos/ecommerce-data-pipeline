import pandas as pd
import sqlite3
from pathlib import Path
import logging
import time
from sqlalchemy import create_engine, text, event, select, inspect

# Loading data validation
try:
    # Extract data = read source file

    # Validate schema = format columns for the table

    # Idetnify missing columns for source data - raise error

    logging.info("Data extracted and validated successfully.")
except FileNotFoundError:
    logging.error("CSV file could not be found!")
    raise

except pd.errors.ParserError:
    logging.error("CSV file could not be parsed.")
    raise
except Exception:
    logging.exception("Unexpected error while extracting orders data.")
    raise


# Function for Record validation
def validate_record_count(connection, table_name, expected_count):

    inspector = inspect(connection)
    allowed_tables = inspector.get_table_names()

    if table_name not in allowed_tables:
        raise ValueError(f"Table {table_name} does not exist.")
    
    actual_count = connection.execute(text(f"SELECT COUNT(*) FROM {table_name}")).scalar_one()
    result = {
        "Table": table_name,
        "Expected": expected_count, 
        "Actual": actual_count,
        "Status": "PASSED"}
    if expected_count != actual_count:
        result["Status"] = "FAILED"
        logging.error(result)
        raise ValueError(f"{table_name} data integrity check failed.")

    logging.info(result)

    return result


# Function for Record validation
def validate_record_count(table_name, expected_count, actual_count):
    if expected_count != actual_count:
        logging.error(
            f"{table_name} count validation failed: "
            f"Expected: {expected_count}, Actual: {actual_count}"
        )
        raise ValueError(f"{table_name} data integrity check failed.")

    logging.info(f"{table_name} count validation passed: "
                 f"Expected: {expected_count}, Actual: {actual_count}")
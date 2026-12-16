import logging
from sqlalchemy import text, inspect

# Function for Record validation
def validate_record_count(connection, table_name, expected_count):

    inspector = inspect(connection)
    allowed_tables = inspector.get_table_names()

    if table_name not in allowed_tables:
        raise ValueError(f"Table {table_name} does not exist.")
    
    actual_count = connection.execute(
        text(f"SELECT COUNT(*) FROM {table_name}")
    ).scalar_one()
    
    result = {
        "Table": table_name,
        "Expected": expected_count, 
        "Actual": actual_count,
        "Status": "PASSED"
    }
    
    if expected_count != actual_count:
        result["Status"] = "FAILED"
        logging.error(result)
        raise ValueError(f"{table_name} data integrity check failed.")

    logging.info(result)

    return result

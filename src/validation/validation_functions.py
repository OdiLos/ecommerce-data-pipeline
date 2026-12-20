import pandas as pd
import logging
from sqlalchemy import text, inspect

# Remove exact duplicates
def remove_exact_duplicates(df):
    duplicate_mask = df.duplicated(keep="first")

    duplicate_records = df[duplicate_mask].copy()
    cleaned_df = df[~duplicate_mask].copy()

    return cleaned_df, duplicate_records


# Fuction to check to validate datasets (missing values, duplicates)
def validate_data_set(df, required_fields, identifier):
    # Ensure identifier is included in required fields
    required_fields = list(required_fields)
    if identifier not in required_fields:
        required_fields = required_fields + [identifier]

    # Identify missing values and duplicate identifiers
    missing_values = df[required_fields].isnull().any(axis=1)
    duplicate_id = df[identifier].duplicated(keep=False)

    # Combine the conditions
    rejection_mask = missing_values | duplicate_id

    # Seperate valid from rejected records
    rejected_records = df[rejection_mask].copy()
    valid_records = df[~rejection_mask].copy() 
    
    # Initialise rejection reasons
    rejection_reason = []

    for index, row in rejected_records.iterrows():
        reasons = []

        # Check for missing required fields
        for field in required_fields:
            if pd.isna(row[field]):
                reasons.append(f"Missing {field}")

        # Check for duplicate identifiers
        if duplicate_id.loc[index]:
            reasons.append(f"Duplicate {identifier}")

        rejection_reason.append('; '.join(reasons))

    rejected_records["rejection_reason"] = rejection_reason

    return valid_records, rejected_records


# Fuction to check to validate orders (missing values, duplicates, invalid values)
def validate_orders(df, required_fields, identifier):
    # Ensure identifier is included in required fields
    required_fields = list(required_fields)
    if identifier not in required_fields:
        required_fields = required_fields + [identifier]

    # Identify missing values and duplicate identifiers
    missing_values = df[required_fields].isnull().any(axis=1)
    invalid_quantity = df["quantity"] <= 0
    invalid_price = df["price"] < 0
    duplicate_id = df[identifier].duplicated(keep=False)

    # Combine the conditions
    rejection_mask = missing_values | invalid_price | invalid_quantity | duplicate_id

    # Seperate valid from rejected orders
    rejected_orders = df[rejection_mask].copy()
    valid_orders = df[~rejection_mask].copy() 
    
    # Initialise rejection reasons
    rejection_reason = []
    
    for index, row in rejected_orders.iterrows():
        reasons = []
    
        # Check for missing required fields
        for field in required_fields:
            if pd.isna(row[field]):
                reasons.append(f"Missing {field}")

        if row["price"] < 0:
            reasons.append(f"Invalid price")

        if row["quantity"] <= 0:
            reasons.append(f"Invalid quantity")
    
        # Check for duplicate identifiers
        if duplicate_id.loc[index]:
            reasons.append(f"Duplicate {identifier}")
    
        rejection_reason.append('; '.join(reasons))
    
    rejected_orders["rejection_reason"] = rejection_reason
    
    return valid_orders, rejected_orders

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

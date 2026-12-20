import pandas as pd
import logging
from pathlib import Path

def extract_data(file_path, required_columns):
    file_name = Path(file_path).name

    try:
        
        # Extract the dataset from source file
        df = pd.read_csv(file_path)
        
        # Schema validation
        missing_columns = [
            column for column in required_columns
            if column not in df.columns
        ]

        if missing_columns:
            logging.error(
                f"Missing required columns from {file_name} dataset: {missing_columns}"
            )
            raise ValueError(
                f"Missing required columns from {file_name} dataset: {missing_columns}"
            )

        logging.info(f"{file_name} dataset extracted and validated successfully.")
    except ValueError:
        raise
    except FileNotFoundError:
        logging.error(f"{file_name} CSV file could not be found!")
        raise
    except pd.errors.ParserError:
        logging.error(f"{file_name} CSV file could not be parsed.")
        raise
    except Exception:
        logging.exception(f"Unexpected error while extracting {file_name} dataset.")
        raise

    return df
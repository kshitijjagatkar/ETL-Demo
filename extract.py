import pandas as pd
import logging

def extract_from_csv(file_path):
    """Extracts data from CSV file."""
    logging.info("Extracting data from CSV...")
    df = pd.read_csv(file_path)
    logging.info(f"Extracted {len(df)} records.")
    return df

import pandas as pd
import logging

def clean_sales_data(df):
    """Perform basic data cleaning and validation."""
    logging.info("Transforming data...")

    # Drop rows with null sales amount
    df = df.dropna(subset=['amount'])

    # Ensure proper data types
    df['date'] = pd.to_datetime(df['date'], errors='coerce')
    df['amount'] = df['amount'].astype(float)

    # Remove invalid dates
    df = df.dropna(subset=['date'])

    logging.info(f"Transformed dataset has {len(df)} valid records.")
    return df

import logging
import os
from dotenv import load_dotenv
from extract import extract_from_csv
from transform import clean_sales_data
from load import load_to_postgres

load_dotenv()

database_password = os.environ.get("DB_PASS")

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def main():
    db_config = {
        "user": "postgres",
        "password": database_password,
        "host": "localhost",
        "port": 5432,
        "database": "etl_demo"
    }

    try:
        logging.info("ETL Pipeline Started")

        # 1. Extract
        df = extract_from_csv("sales_data.csv")

        # 2. Transform
        df_clean = clean_sales_data(df)

        # 3. Load
        load_to_postgres(df_clean, "sales", db_config)

        logging.info("ETL Pipeline Completed Successfully")

    except Exception as e:
        logging.error(f"Pipeline failed: {e}")

if __name__ == "__main__":
    main()

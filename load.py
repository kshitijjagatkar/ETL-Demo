from sqlalchemy import create_engine
import logging

def load_to_postgres(df, table_name, db_config):
    """Load the transformed data into PostgreSQL."""
    logging.info(f"Loading data into PostgreSQL table: {table_name}")

    conn_str = (
        f"postgresql+psycopg2://{db_config['user']}:{db_config['password']}@"
        f"{db_config['host']}:{db_config['port']}/{db_config['database']}"
    )

    engine = create_engine(conn_str)
    df.to_sql(table_name, engine, if_exists='append', index=False)

    logging.info("Data loaded successfully.")

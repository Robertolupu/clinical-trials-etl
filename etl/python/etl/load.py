import pandas as pd
import psycopg2
import os

from utils.db_utils import create_tables, drop_tables, truncate_tables, upload_dataframe_to_table, merge_tables
from utils.utils import get_transformation_file_path


def load_data(logger, timestamp, incremental: bool = False, reset_system: bool = False) -> None:
    """Load Silver data into PostgreSQL."""
    logger.info(f"Starting data load process with incremental={incremental}, reset_system={reset_system}")
    if reset_system:
        drop_tables(logger)
    create_tables(logger)
    if not incremental:
        truncate_tables(logger, "ods")
    truncate_tables(logger, "stg")

    csv_path = get_transformation_file_path(timestamp)
    upload_dataframe_to_table(logger, csv_path)
    merge_tables(logger, timestamp)


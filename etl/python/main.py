
from time import time
import logging
from datetime import datetime
import argparse
import os
from dotenv import load_dotenv

from etl.extract import extract_data
from etl.transform import transform_data
from etl.load import load_data



logging.basicConfig(level=logging.INFO, format='%(asctime)s %(levelname)s %(message)s', force=True)
logger = logging.getLogger(__name__)

# Load .env from parent directory
dotenv_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../..', '.env'))
if os.path.exists(dotenv_path):
    load_dotenv(dotenv_path)
else:
    load_dotenv()

if __name__ == "__main__":
    start_time = time()
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    logger.info("ETL process started.")

    parser = argparse.ArgumentParser(description="ETL process")
    parser.add_argument("--incremental", action="store_true", help="Run in incremental mode", default=False)
    parser.add_argument("--reset_system", action="store_true", help="Reset the system", default=False)
    parser.add_argument("--process", choices=["extract", "transform", "load", "all"], help="ETL process to run", default="all")
    args = parser.parse_args()

    reset_system = args.reset_system
    incremental = False if reset_system else args.incremental

    if args.process == "transform":
        timestamp = list(sorted(os.listdir('/app/data/bronze')))[-1].split('.')[0].replace('extraction_clin_trials-_', '')
    if args.process == "load":
        timestamp = list(sorted(os.listdir('/app/data/silver')))[-1].split('.')[0].replace('transformation_clin_trials-_', '')

    if args.process in ("extract", "all"):
        extract_data(logger, timestamp, incremental)
    if args.process in ("transform", "all"):
        transform_data(logger, timestamp)
    if args.process in ("load", "all"):
        load_data(logger, timestamp, incremental, reset_system)

    end_time = time()
    logger.info(f"ETL process completed in {end_time - start_time} seconds.")
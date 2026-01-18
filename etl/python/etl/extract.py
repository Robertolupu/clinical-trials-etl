import pandas as pd
import requests

from utils.constants import API_BASE_URL, API_ENDPOINT
from utils.utils import save_dataframe_to_csv, get_extraction_file_path

def extract_data_from_api(logger, endpoint, incremental: bool = False) -> pd.DataFrame:
    """Extract data from a paginated API endpoint."""
    base_url = f"{API_BASE_URL}{endpoint}"
    logger.info(f"Starting data extraction from {base_url} with incremental={incremental}")
    page = 1
    all_data = []

    while True:
        response = requests.get(base_url, params={"page": page, "incremental": incremental})
        if response.status_code != 200:
            logger.error(f"Failed to fetch data from API: {response.status_code}")
            break

        data = response.json().get("results", [])
        if not data:
            break

        all_data.extend(data)
        logger.info(f"Extracted page {page} with {len(data)} records.")
        page += 1

    return pd.DataFrame(all_data)


def extract_data(logger, timestamp: str, incremental: bool = False) -> None:
    """Extract data from API and save to CSV file."""
    df = extract_data_from_api(logger, API_ENDPOINT, incremental)
    output_path = get_extraction_file_path(timestamp)
    save_dataframe_to_csv(logger, df, output_path)

    


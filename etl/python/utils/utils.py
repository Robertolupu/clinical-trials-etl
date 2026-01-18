import os
import numpy as np
import pandas as pd

from utils.constants import DATA_PATH, BRONZE_FOLDER, SILVER_FOLDER, API_ENDPOINT

def study_text_lengths(logger, df: pd.DataFrame) -> None:
    text_columns = [
        "organization_full_name", "organization_class", "responsible_party", "brief_title", "full_title",
        "overall_status", "start_date", "standard_age", "conditions", "primary_purpose", "interventions",
        "intervention_description", "study_type", "phases", "outcome_measure", "medical_subject_headings"
    ]

    for col in text_columns:
        lengths = df[col].astype(str).str.len()
        logger.info(f"Column: {col}")
        logger.info(f"  Mean: {lengths.mean():.2f}")
        logger.info(f"  Std: {lengths.std():.2f}")
        logger.info(f"  Min: {lengths.min()}")
        logger.info(f"  25%: {np.percentile(lengths, 25)}")
        logger.info(f"  50%: {np.percentile(lengths, 50)}")
        logger.info(f"  75%: {np.percentile(lengths, 75)}")
        logger.info(f"  Max: {lengths.max()}")
        logger.info("######################################n")

def get_extraction_file_path(timestamp: str) -> str:
    """Construct the file path for the extraction CSV file."""
    filename = f"extraction_{API_ENDPOINT.replace('/', '-')}_{timestamp}.csv"
    return os.path.join(DATA_PATH, BRONZE_FOLDER, filename)

def get_transformation_file_path(timestamp: str) -> str:
    """Construct the file path for the transformation CSV file."""
    filename = f"transformation_{API_ENDPOINT.replace('/', '-')}_{timestamp}.csv"
    return os.path.join(DATA_PATH, SILVER_FOLDER, filename)

def save_dataframe_to_csv(logger, df: pd.DataFrame, output_path: str) -> None:
    """Save DataFrame to a CSV file."""
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)
    logger.info(f"DataFrame saved to {output_path}")
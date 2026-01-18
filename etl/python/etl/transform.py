import hashlib
import pandas as pd

from utils.utils import save_dataframe_to_csv, study_text_lengths, get_extraction_file_path, get_transformation_file_path

def add_md5_hash(df: pd.DataFrame) -> pd.DataFrame:
    df["md5_hash"] = df.apply(lambda row: hashlib.md5(
        '|'.join([str(row[col]) for col in df.columns if col != 'id']).encode('utf-8')).hexdigest(), axis=1)
    return df

def clean_start_date(val):
    if isinstance(val, str) and val.strip().lower() == "unknown":
        return None
    if isinstance(val, str) and len(val) == 7 and val[4] == '-' and val[6].isdigit():
        return val + "-01"
    return val

def transform_data(logger, timestamp: str) -> pd.DataFrame:
    """Apply transformations to the DataFrame as needed."""
    csv_path = get_extraction_file_path(timestamp)
    df = pd.read_csv(csv_path)

    df = add_md5_hash(df)
    
    df["responsible_party"] = df["responsible_party"].str.upper()
    
    df["standard_age"] = df["standard_age"].replace({
        'ADULT OLDER_ADULT': 'OLDER',
        'CHILD ADULT': 'ADULT',
        'CHILD ADULT OLDER_ADULT': 'UNKNOWN',
        'OLDER_ADULT': 'OLDER',
    }).fillna('UNKNOWN')
    
    df['study_type'] = df['study_type'].str.upper()
    
    df['phases'] = df['phases'].str.upper().replace({
        'PHASE1, PHASE2': 'PHASE1-2',
        'PHASE2, PHASE3': 'PHASE2-3',
        'NA': 'UNKNOWN',
        'NO PHASES LISTED': 'UNKNOWN',
    }).fillna('UNKNOWN')

    df['primary_purpose'] = df['primary_purpose'].str.upper()
    df['organization_class'] = df['organization_class'].str.upper()

    df['start_date'] = df['start_date'].apply(clean_start_date)
    df['start_date'] = pd.to_datetime(df['start_date'], errors='coerce')
    df['start_date'] = df['start_date'].dt.strftime('%Y-%m-%d')

    output_path = get_transformation_file_path(timestamp)
    save_dataframe_to_csv(logger, df, output_path)
    return df

    

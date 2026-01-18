"""
Si tingués més temps i projectes tindría una librería propia per a que funcioni amb aquest framework.
De forma que hi hagué una classe capaç de llegir el fitxer de configuració per saber quines taules stg, ods, aux n'hi ha i quines
son les seves ddls, inserts, etc.
Ja que gairebé totes les ETLs tindrien la mateixa estructura i seria molt més fàcil de mantenir i ràpid de programar noves ETL.

En aquest cas està una mica harcodejat i sense parametritzar les queries"""

import os
import psycopg2

def get_db_connection():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "db"),
        port=os.getenv("DB_PORT", 5432),
        dbname=os.getenv("DB_NAME", "etldb"),
        user=os.getenv("DB_USER", "etluser"),
        password=os.getenv("DB_PASSWORD", "etlpassword")
    )

def create_tables(logger, table_type: str = None):
    """Create necessary tables in the database."""
    logger.info("Creating tables...")
    conn = get_db_connection()
    cur = conn.cursor()
    for ddl in list(sorted(os.listdir('/app/query/create/'))):
        logger.debug(f"Processing DDL file: {ddl}")
        if (table_type and table_type in ddl) or (not table_type):
            with open(os.path.join('/app/query/create/', ddl), 'r') as f:
                cur.execute(f.read())
                logger.info(f"Created table {ddl}")
    conn.commit()
    cur.close()
    conn.close()

    

def drop_tables(logger, table_type: str = None):
    """Drop existing tables in the database."""
    logger.info("Dropping tables...")
    conn = get_db_connection()
    cur = conn.cursor()
    for ddl in os.listdir('/app/query/drop/'):
        if (table_type and table_type in ddl) or (not table_type):
            with open(os.path.join('/app/query/drop/', ddl), 'r') as f:
                cur.execute(f.read())
                logger.info(f"Dropped table {ddl}")
    conn.commit()
    cur.close()
    conn.close()

def truncate_tables(logger, table_type: str = None):
    """Truncate existing tables in the database."""
    logger.info("Truncating tables...")
    conn = get_db_connection()
    cur = conn.cursor()
    for ddl in os.listdir('/app/query/truncate/'):
        if (table_type and table_type in ddl) or (not table_type):
            with open(os.path.join('/app/query/truncate/', ddl), 'r') as f:
                cur.execute(f.read())
                logger.info(f"Truncated table {ddl}")
    conn.commit()
    cur.close()
    conn.close()

def upload_dataframe_to_table(logger, csv_path: str) -> None:
    """Upload DataFrame from CSV to PostgreSQL table."""
    logger.info(f"Uploading data from {csv_path} to stg_clin_trials...")
    conn = get_db_connection()
    cur = conn.cursor()
    with open(csv_path, 'r') as f:
            cur.copy_expert(
        """
        COPY etl.stg_clin_trials (id, organization_full_name,organization_class,responsible_party,brief_title,full_title,overall_status,start_date,standard_age,conditions,primary_purpose,interventions,intervention_description,study_type,phases,outcome_measure,medical_subject_headings,md5_hash)
        FROM STDIN
        WITH (FORMAT CSV, HEADER TRUE)
        """,
        f
    )
    conn.commit()
    cur.close()
    conn.close()
    logger.info(f"Uploaded data from {csv_path} to stg_clin_trials.")

def merge_tables(logger, timestamp) -> None:
    """Merge data from source_table into target_table based on key_columns."""
    logger.info("Merging data into ods_clin_trials table...")
    conn = get_db_connection()
    cur = conn.cursor()

    with open('/app/query/update/update_ods_clin_trials.sql', 'r') as f:
        query = f.read()
        cur.execute(query, (timestamp,))
        logger.info("Updated data in ods_clin_trials table.")
    with open('/app/query/insert/insert_into_ods_clin_trials.sql', 'r') as f:
        query = f.read()
        cur.execute(query, (timestamp, timestamp))
        logger.info("Inserted new data into ods_clin_trials table.")

    conn.commit()
    cur.close()
    conn.close()
    logger.info("Merged data into ods_clin_trials table.")
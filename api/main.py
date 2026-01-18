
from fastapi import FastAPI, Query
from fastapi.responses import JSONResponse
import psycopg2
import os

app = FastAPI()

def get_db_connection():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "db"),
        port=os.getenv("DB_PORT", 5432),
        dbname=os.getenv("DB_NAME", "etldb"),
        user=os.getenv("DB_USER", "etluser"),
        password=os.getenv("DB_PASSWORD", "etlpassword")
    )

@app.get("/clin_trials/")
def get_clin_trials(page: int = Query(1, ge=1), incremental: bool = Query(False)):
    page_size = 10000
    offset = (page - 1) * page_size
    conn = get_db_connection()
    cur = conn.cursor()
    table_name = "clin_trials2" if incremental else "clin_trials"
    cur.execute(f"""
        SELECT id, organization_full_name, organization_class, responsible_party, brief_title, full_title, overall_status, start_date, standard_age, conditions, primary_purpose, interventions, intervention_description, study_type, phases, outcome_measure, medical_subject_headings
        FROM source.{table_name}
        ORDER BY id
        LIMIT %s OFFSET %s
    """, (page_size, offset))
    rows = cur.fetchall()
    columns = [desc[0] for desc in cur.description]
    cur.close()
    conn.close()
    results = [dict(zip(columns, row)) for row in rows]
    return JSONResponse(content={"page": page, "page_size": page_size, "results": results})

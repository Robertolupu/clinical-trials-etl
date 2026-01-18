
# Clinical Trials ETL

## Project Overview
This project is an ETL pipeline for clinical trials data. It extracts data from an API, transforms it using Pandas and loads it into a PostgreSQL database. The API and the DataBase are dockerized and made as simple as possible because their purpose is to simulate there is a productive API and Database which the ETL uses for extraction and load. Even though source and etl schemas are located in the same Database we simulate there are not.

## Architecture Diagram

![Architecture Diagram](images/diagram.png)

## Local Setup Instructions

1. **Clone the repository:**
	```sh
	git clone https://github.com/Robertolupu/clinical-trials-etl.git
	cd clinical-trials-etl
	```

2. **Configure environment variables:**
	- Copy the `.env` file in the project root and edit it as needed.
	- Extract the two csv into the db/data folder so their paths look like these:
			> db\data\clin_trials.csv
			> db\data\clin_trials2.csv 

3. **Build and start all services:**
	```sh
	docker compose up --build
	```
	This will start the PostgreSQL database, FastAPI, and the ETL (using its default parameters).

4. **Run ETL manually with flags (optional):**
	```sh
	docker compose run etl --incremental --reset_system --process all
	```
    Add the --incremental parameter for an incremental load (the api also receives this flag and gives other data to test and simulate the process).
    Add the --reset_system parameter for recreating tables in etl.
    Add the --process parameter to execute only one of the etl processes (extract, transform or load). All is the default value.


5. **Access the API:**
	- Visit [http://localhost:8000/docs](http://localhost:8000/docs) for the FastAPI Swagger UI.

## Design Decisions
- **Containerization:** All components are Dockerized for reproducibility and isolation.
- **PostgreSQL:** Chosen for its reliability and support for advanced SQL features (enums, indexing).
- **FastAPI:** Provides a modern, async API layer with automatic docs.
- **ETL in Python:** Leverages pandas for robust data cleaning and transformation.
- **Medallion architecture** Saved raw data in bronze folder, transformed data in silver folder, and the gold layer Database.
- **Schema separation:** Used staging and ods tables for data lineage.
- **MD5 Hashing:** Used for efficient change detection and incremental updates.
- **KPIs** query/select folder has some queries that calculate some KPIs 

## Trade-offs and Limitations
- **Startup order:** Docker Compose `depends_on` does not guarantee DB readiness; a wait script may be needed for production.
- **Large CSVs:** Initial load may be slow for very large files; consider chunked processing for scalability. Something like COPY to Redshift from S3 using Cloud tools.
- **No authentication:** The API is open by default for local development.

## Time Allocation Breakdown
- Project setup, Docker, and environment: 15%
- Database schema and SQL scripts: 20%
- ETL pipeline (extract, transform, load): 30%
- API development: 5%
- Testing, debugging, and documentation: 30%

## Future Improvements & Scalability
- Implement standard ETL python package for ETL common operations.
- Actually using the config folder.
- Implement chunked/batch ETL for very large datasets.
- Add monitoring and alerting like Grafana.
- Use a workflow orchestrator like Airflow for production ETL scheduling.
- Support for cloud deployment AWS.
- Cloud secrets manager like aws secrets.


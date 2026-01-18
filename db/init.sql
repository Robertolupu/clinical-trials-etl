
CREATE SCHEMA IF NOT EXISTS source;
CREATE SCHEMA IF NOT EXISTS etl;

-- 2. Create table in source schema matching the CSV columns

CREATE TABLE IF NOT EXISTS source.clin_trials (
	id INTEGER,
	organization_full_name TEXT,
	organization_class TEXT,
	responsible_party TEXT,
	brief_title TEXT,
	full_title TEXT,
	overall_status TEXT,
	start_date TEXT,
	standard_age TEXT,
	conditions TEXT,
	primary_purpose TEXT,
	interventions TEXT,
	intervention_description TEXT,
	study_type TEXT,
	phases TEXT,
	outcome_measure TEXT,
	medical_subject_headings TEXT
);

CREATE TABLE IF NOT EXISTS source.clin_trials2 (
	id INTEGER,
	organization_full_name TEXT,
	organization_class TEXT,
	responsible_party TEXT,
	brief_title TEXT,
	full_title TEXT,
	overall_status TEXT,
	start_date TEXT,
	standard_age TEXT,
	conditions TEXT,
	primary_purpose TEXT,
	interventions TEXT,
	intervention_description TEXT,
	study_type TEXT,
	phases TEXT,
	outcome_measure TEXT,
	medical_subject_headings TEXT
);

-- 3. Import data from CSV (edit path as needed)
COPY source.clin_trials(
	id,
	organization_full_name,
	organization_class,
	responsible_party,
	brief_title,
	full_title,
	overall_status,
	start_date,
	standard_age,
	conditions,
	primary_purpose,
	interventions,
	intervention_description,
	study_type,
	phases,
	outcome_measure,
	medical_subject_headings
) FROM '/docker-entrypoint-initdb.d/data/clin_trials.csv' DELIMITER ',' CSV HEADER;

COPY source.clin_trials2(
	id,
	organization_full_name,
	organization_class,
	responsible_party,
	brief_title,
	full_title,
	overall_status,
	start_date,
	standard_age,
	conditions,
	primary_purpose,
	interventions,
	intervention_description,
	study_type,
	phases,
	outcome_measure,
	medical_subject_headings
) FROM '/docker-entrypoint-initdb.d/data/clin_trials2.csv' DELIMITER ',' CSV HEADER;

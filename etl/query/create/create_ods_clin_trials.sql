CREATE TABLE IF NOT EXISTS etl.ods_clin_trials (
	id								INTEGER PRIMARY KEY,
	cd_md5_hash						CHAR(32),
	cd_organization_class			organization_class_enum,
	cd_overall_status				overall_status_enum,
	cd_phases				 		phases_enum,
	cd_primary_purpose				primary_purpose_enum,
	cd_responsible_party			responsible_party_enum,
	cd_standard_age					standard_age_enum,
	cd_study_type					study_type_enum,
	txt_brief_title					VARCHAR(512),
	txt_conditions					TEXT,
	txt_full_title					VARCHAR(1024),
	txt_interventions				TEXT,
	txt_intervention_description	TEXT,
	txt_medical_subject_headings	TEXT,
	txt_organization_full_name		VARCHAR(256),
	txt_outcome_measure				TEXT,
	dt_start_date					DATE,
	ts_ingestion_timestamp			TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
	ts_modification_timestamp		TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_ods_clin_trials_id ON etl.ods_clin_trials(id);
CREATE INDEX IF NOT EXISTS idx_ods_clin_trials_md5 ON etl.ods_clin_trials(cd_md5_hash);
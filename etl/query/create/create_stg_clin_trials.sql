CREATE TABLE IF NOT EXISTS etl.stg_clin_trials (
	id							INTEGER PRIMARY KEY,
	organization_full_name		VARCHAR(256),
	organization_class			organization_class_enum,
	responsible_party			responsible_party_enum,
	brief_title					VARCHAR(512),
	full_title					VARCHAR(1024),
	overall_status				overall_status_enum,
	start_date					DATE,
	standard_age				standard_age_enum,
	conditions					TEXT,
	primary_purpose				primary_purpose_enum,
	interventions				TEXT,
	intervention_description	TEXT,
	study_type					study_type_enum,
	phases				 		phases_enum,
	outcome_measure				TEXT,
	medical_subject_headings	TEXT,
	md5_hash					CHAR(32)
);

CREATE INDEX IF NOT EXISTS idx_stg_clin_trials_id ON etl.stg_clin_trials(id);
CREATE INDEX IF NOT EXISTS idx_stg_clin_trials_md5 ON etl.stg_clin_trials(md5_hash);
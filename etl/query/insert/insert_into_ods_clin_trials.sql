INSERT INTO etl.ods_clin_trials (
    id,
    cd_md5_hash,
	cd_organization_class,
	cd_overall_status,
	cd_phases,
	cd_primary_purpose,
	cd_responsible_party,
	cd_standard_age,
	cd_study_type,
	txt_brief_title,
	txt_conditions,
	txt_full_title,
	txt_interventions,
	txt_intervention_description,
	txt_medical_subject_headings,
	txt_organization_full_name,
	txt_outcome_measure,
	dt_start_date,
	ts_ingestion_timestamp,
	ts_modification_timestamp
)
SELECT
    stg.id,
    stg.md5_hash,
    stg.organization_class,
    stg.overall_status,
    stg.phases,
    stg.primary_purpose,
    stg.responsible_party,
    stg.standard_age,
    stg.study_type,
    stg.brief_title,
    stg.conditions,
    stg.full_title,
    stg.interventions,
    stg.intervention_description,
    stg.medical_subject_headings,
    stg.organization_full_name,
    stg.outcome_measure,
    stg.start_date,
    %s,
    %s
FROM etl.stg_clin_trials stg
WHERE NOT EXISTS (
    SELECT 1 FROM etl.ods_clin_trials ods WHERE ods.id = stg.id
);

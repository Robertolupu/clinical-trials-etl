UPDATE etl.ods_clin_trials ods
SET
	cd_md5_hash = stg.md5_hash,
	cd_organization_class = stg.organization_class,
	cd_overall_status = stg.overall_status,
	cd_phases = stg.phases,
	cd_primary_purpose = stg.primary_purpose,
	cd_responsible_party = stg.responsible_party,
	cd_standard_age = stg.standard_age,
	cd_study_type = stg.study_type,
	txt_brief_title = stg.brief_title,
	txt_conditions = stg.conditions,
	txt_full_title = stg.full_title,
	txt_interventions = stg.interventions,
	txt_intervention_description = stg.intervention_description,
	txt_medical_subject_headings = stg.medical_subject_headings,
	txt_organization_full_name = stg.organization_full_name,
	txt_outcome_measure = stg.outcome_measure,
	dt_start_date = stg.start_date,
	ts_modification_timestamp = %s
FROM etl.stg_clin_trials stg
WHERE stg.id = ods.id
  AND ods.cd_md5_hash <> stg.md5_hash;
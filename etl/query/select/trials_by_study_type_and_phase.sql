-- Count of clinical trials by study type and phase, ordered by trial count descending
SELECT cd_study_type, cd_phases, COUNT(*) AS trial_count
FROM etl.ods_clin_trials
WHERE cd_phases != 'UNKNOWN'-- With this exclusion we see all phases that are not UNKNOWN, are INTERVENTIONAL cd_study_type
GROUP BY cd_study_type, cd_phases
ORDER BY trial_count DESC;
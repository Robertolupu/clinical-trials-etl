-- Most participating organizations in clinical trials and their primary purposes
-- Similar KPIs could be calculated for other dimensions like study type, phases, etc.
WITH org_trial_counts AS (
    SELECT 
        txt_organization_full_name AS Organization, 
        COUNT(*) AS Number_of_Trials
    FROM etl.ods_clin_trials
    GROUP BY txt_organization_full_name
)
SELECT 
    txt_organization_full_name AS Organization, 
    cd_primary_purpose as Purpose,
    COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (PARTITION BY txt_organization_full_name) AS Percentage_of_Trials,
    COALESCE(otc.Number_of_Trials, 0) AS Number_of_Trials
FROM etl.ods_clin_trials ods
LEFT JOIN org_trial_counts otc
    ON ods.txt_organization_full_name = otc.Organization
GROUP BY ods.txt_organization_full_name, ods.cd_primary_purpose, otc.Number_of_Trials 
ORDER BY Number_of_Trials DESC, Percentage_of_Trials DESC;
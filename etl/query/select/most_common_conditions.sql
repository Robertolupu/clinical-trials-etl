-- Top 10 most common conditions studied in clinical trials
SELECT txt_conditions, COUNT(*) AS count
FROM etl.ods_clin_trials
GROUP BY txt_conditions
ORDER BY count DESC
LIMIT 10;
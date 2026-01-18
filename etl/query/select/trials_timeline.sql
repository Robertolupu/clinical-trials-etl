-- Number of clinical trials started each year, ordered by trial count descending
SELECT EXTRACT(YEAR FROM dt_start_date) AS year,
       COUNT(*) AS trial_count
FROM etl.ods_clin_trials
WHERE dt_start_date IS NOT NULL AND ts_modification_timestamp IS NOT NULL
GROUP BY year
ORDER BY trial_count DESC;
-- Not as useful in a query but could be in a report
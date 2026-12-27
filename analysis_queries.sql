-- SQLite. Load data/survey_responses.csv into a table named responses.

-- 1. NPS and CSAT by month
SELECT strftime('%Y-%m', response_date) AS month, COUNT(*) AS responses,
  ROUND(100.0 * (SUM(nps_score >= 9) - SUM(nps_score <= 6)) / COUNT(*), 1) AS nps,
  ROUND(100.0 * AVG(csat_score >= 4), 1) AS csat_pct
FROM responses GROUP BY month ORDER BY month;

-- 2. Weakest region and product combinations
SELECT region, product, COUNT(*) AS responses,
  ROUND(100.0 * (SUM(nps_score >= 9) - SUM(nps_score <= 6)) / COUNT(*), 1) AS nps
FROM responses GROUP BY region, product HAVING COUNT(*) >= 50 ORDER BY nps LIMIT 5;

-- 3. Effect of resolution time
SELECT CASE WHEN resolution_hours <= 12 THEN '0-12h'
            WHEN resolution_hours <= 24 THEN '12-24h'
            WHEN resolution_hours <= 48 THEN '24-48h' ELSE '48h+' END AS bucket,
  COUNT(*) AS responses,
  ROUND(100.0 * (SUM(nps_score >= 9) - SUM(nps_score <= 6)) / COUNT(*), 1) AS nps
FROM responses GROUP BY bucket ORDER BY MIN(resolution_hours);

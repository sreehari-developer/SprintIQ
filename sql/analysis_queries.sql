-- 1. Average absolute timing error by lighting
SELECT lighting, COUNT(*) AS records,
       AVG(ABS(ai_time_s - actual_time_s)) AS mae_seconds
FROM athlete_results
GROUP BY lighting
ORDER BY mae_seconds DESC;

-- 2. Average timing error by occlusion
SELECT occlusion, AVG(ABS(ai_time_s - actual_time_s)) AS mae_seconds
FROM athlete_results
GROUP BY occlusion
ORDER BY mae_seconds DESC;

-- 3. Rank agreement
SELECT
  100.0 * SUM(CASE WHEN ai_rank = actual_rank THEN 1 ELSE 0 END) / COUNT(*) AS rank_match_percent
FROM athlete_results;

-- 4. Find records with large timing differences (threshold is an example)
SELECT race_id, athlete_id, actual_time_s, ai_time_s,
       ABS(ai_time_s - actual_time_s) AS absolute_error
FROM athlete_results
WHERE ABS(ai_time_s - actual_time_s) > 0.10
ORDER BY absolute_error DESC;

-- 5. Compare error by camera angle
SELECT camera_angle, COUNT(*) AS records,
       AVG(ABS(ai_time_s - actual_time_s)) AS mae_seconds
FROM athlete_results
GROUP BY camera_angle
ORDER BY mae_seconds DESC;

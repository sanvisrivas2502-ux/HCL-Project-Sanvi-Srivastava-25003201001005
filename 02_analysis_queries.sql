
-- 1. Total records
SELECT COUNT(*) AS total_records
FROM YOUTUBE_VIDEOS;

-- 2. Total views
SELECT SUM(views) AS total_views
FROM YOUTUBE_VIDEOS;

-- 3. Average engagement rate
SELECT ROUND(AVG(engagement_rate), 2) AS avg_engagement_rate
FROM YOUTUBE_VIDEOS;

-- 4. Top 10 channels by total views
SELECT channel_title, SUM(views) AS total_views
FROM YOUTUBE_VIDEOS
GROUP BY channel_title
ORDER BY total_views DESC
FETCH FIRST 10 ROWS ONLY;

-- 5. Engagement rate by category
SELECT category_name,
       ROUND(AVG(engagement_rate), 2) AS avg_engagement_rate
FROM YOUTUBE_VIDEOS
GROUP BY category_name
ORDER BY avg_engagement_rate DESC;

-- 6. Engagement by publishing hour
SELECT publish_hour,
       ROUND(AVG(engagement_rate), 2) AS avg_engagement_rate
FROM YOUTUBE_VIDEOS
GROUP BY publish_hour
ORDER BY avg_engagement_rate DESC;

-- 7. Engagement by publishing day
SELECT publish_day,
       ROUND(AVG(engagement_rate), 2) AS avg_engagement_rate
FROM YOUTUBE_VIDEOS
GROUP BY publish_day
ORDER BY avg_engagement_rate DESC;

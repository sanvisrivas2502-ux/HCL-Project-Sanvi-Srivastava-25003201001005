
-- View 1: Overall engagement summary
CREATE OR REPLACE VIEW VW_ENGAGEMENT_SUMMARY AS
SELECT
    COUNT(*) AS total_videos,
    SUM(views) AS total_views,
    SUM(likes) AS total_likes,
    SUM(dislikes) AS total_dislikes,
    SUM(comment_count) AS total_comments,
    ROUND(AVG(engagement_rate), 2) AS avg_engagement_rate
FROM YOUTUBE_VIDEOS;


-- View 2: Category performance
CREATE OR REPLACE VIEW VW_CATEGORY_PERFORMANCE AS
SELECT
    category_name,
    COUNT(*) AS total_videos,
    SUM(views) AS total_views,
    ROUND(AVG(engagement_rate), 2) AS avg_engagement_rate
FROM YOUTUBE_VIDEOS
GROUP BY category_name;


-- View 3: Channel performance
CREATE OR REPLACE VIEW VW_CHANNEL_PERFORMANCE AS
SELECT
    channel_title,
    COUNT(*) AS total_videos,
    SUM(views) AS total_views,
    ROUND(AVG(engagement_rate), 2) AS avg_engagement_rate
FROM YOUTUBE_VIDEOS
GROUP BY channel_title;

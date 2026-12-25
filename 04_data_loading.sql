
-- Data Loading Script
-- Project: Social Media Engagement Analysis
-- Source: dataset/final_data.csv
-- Target Table: YOUTUBE_VIDEOS

-- Data is preprocessed using Python.
-- Load the cleaned CSV into YOUTUBE_VIDEOS
-- using Oracle SQL Developer's Import Data feature.

-- After importing, verify the records:

SELECT COUNT(*) AS total_records
FROM YOUTUBE_VIDEOS;

SELECT *
FROM YOUTUBE_VIDEOS
FETCH FIRST 10 ROWS ONLY;

-- Check for NULL engagement rates:

SELECT COUNT(*) AS null_engagement_rates
FROM YOUTUBE_VIDEOS
WHERE engagement_rate IS NULL;

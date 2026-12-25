
CREATE TABLE YOUTUBE_VIDEOS (
    video_id VARCHAR2(50),
    trending_date VARCHAR2(30),
    title VARCHAR2(1000),
    channel_title VARCHAR2(300),
    category_id NUMBER,
    category_name VARCHAR2(100),
    publish_time VARCHAR2(50),
    tags VARCHAR2(2000),
    views NUMBER(15),
    likes NUMBER(15),
    dislikes NUMBER(15),
    comment_count NUMBER(15),
    thumbnail_link VARCHAR2(500),
    comments_disabled NUMBER(1),
    ratings_disabled NUMBER(1),
    video_error_or_removed NUMBER(1),
    description CLOB,
    engagement NUMBER(15),
    engagement_rate NUMBER(12,6),
    publish_hour NUMBER(2),
    publish_day VARCHAR2(20)
);

import pandas as pd

data = pd.read_csv("dataset/cleaned_data.csv")

data["engagement"] = data["likes"] + data["dislikes"] + data["comment_count"]

data["engagement_rate"] = (data["engagement"] / data["views"]) * 100

print("\nAverage engagement rate:")
print(data["engagement_rate"].mean())

print("\nTop 10 videos by engagement rate:")
print(data.nlargest(10, "engagement_rate")[["title", "channel_title", "views", "engagement_rate"]])

print("\nAverage engagement rate by category:")
print(data.groupby("category_id")["engagement_rate"].mean().sort_values(ascending=False))

data.to_csv("dataset/engagement_data.csv", index=False)

print("\nEngagement analysis completed!")
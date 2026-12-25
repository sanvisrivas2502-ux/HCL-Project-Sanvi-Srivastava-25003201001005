import pandas as pd

data = pd.read_csv("dataset/final_data.csv")

data["publish_time"] = pd.to_datetime(data["publish_time"], utc=True)

data["publish_hour"] = data["publish_time"].dt.hour
data["publish_day"] = data["publish_time"].dt.day_name()

print("\nAverage engagement by publishing hour:")
print(data.groupby("publish_hour")["engagement_rate"].mean().sort_values(ascending=False))

print("\nAverage engagement by publishing day:")
print(data.groupby("publish_day")["engagement_rate"].mean().sort_values(ascending=False))

data.to_csv("dataset/final_data.csv", index=False)

print("\nTime analysis completed!")
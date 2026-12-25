import pandas as pd

data = pd.read_csv("dataset/cleaned_data.csv")

print("\nTotal videos:", len(data))

print("\nTotal views:", data["views"].sum())

print("\nAverage views:", data["views"].mean())

print("\nAverage likes:", data["likes"].mean())

print("\nAverage comments:", data["comment_count"].mean())

print("\nTop 10 most viewed videos:")
print(data.nlargest(10, "views")[["title", "channel_title", "views"]])

print("\nTop 10 channels by total views:")
print(data.groupby("channel_title")["views"].sum().nlargest(10))